// Run: node Files/planner-shared/test/bank.test.mjs   (an in-memory Firestore stands in for the real one)
import assert from "node:assert/strict";
import { createPlanner } from "../planner-data.js";
import { bankItem, bankByProduct, bankFor, sessionFromBankItem } from "../planner-logic.js";

const DEL = Symbol("del");
function fakeFs() {
  const store = {}, subs = {};
  const notify = (k) => (subs[k] || []).forEach((f) => f({ exists: () => k in store, data: () => JSON.parse(JSON.stringify(store[k])) }));
  const setPath = (o, path, v) => {
    const p = path.split("."); let t = o;
    p.slice(0, -1).forEach((k) => { t = t[k] = t[k] || {}; });
    v === DEL ? delete t[p.at(-1)] : (t[p.at(-1)] = v);
  };
  const merge = (t, s) => Object.keys(s).forEach((k) => (s[k] && typeof s[k] === "object" && !Array.isArray(s[k]) ? merge((t[k] = t[k] || {}), s[k]) : (t[k] = s[k])));
  return {
    store,
    db: {},
    fs: {
      doc: (_db, _c, id) => ({ id }),
      deleteField: () => DEL,
      onSnapshot: (ref, ok) => { (subs[ref.id] = subs[ref.id] || []).push(ok); queueMicrotask(() => notify(ref.id)); return () => {}; },
      writeBatch: () => {
        const ops = [];
        return {
          set: (ref, d, o) => ops.push(() => { store[ref.id] = store[ref.id] || {}; merge(store[ref.id], JSON.parse(JSON.stringify(d))); }),
          update: (ref, path, v) => ops.push(() => { assert.ok(store[ref.id], "update of a missing record " + ref.id); setPath(store[ref.id], path, v); }),
          commit: async () => { const ids = new Set(); ops.forEach((f) => f()); Object.keys(store).forEach((k) => ids.add(k)); ids.forEach(notify); },
        };
      },
    },
  };
}

const f = fakeFs(), pl = createPlanner({ fs: f.fs, db: f.db, now: () => 1000 });
await pl.ready;

// goals (products)
pl.put("goals", { id: "g_eti", title: "ETI", mode: "short" });
pl.put("goals", { id: "g_coath", title: "Coath", mode: "short" });
pl.setOrder("goals", ["g_eti", "g_coath"]);

// add bank items
const a = pl.put("bank", bankItem({ title: "dark mode", goalId: "g_coath" }, 2));
const b = pl.put("bank", bankItem({ title: "fix map zoom", goalId: "g_eti" }, 1));
const c = pl.put("bank", bankItem({ title: "random idea" }, 3));
await pl.flushed();
assert.equal(pl.data().bank.length, 3);
assert.ok(f.store.planner.bank[a.id], "bank items live in the main record");

const groups = bankByProduct(pl.data());
assert.deepEqual(groups.map((g) => g.goalId), ["g_eti", "g_coath", null]);   // goal order, no-product last
assert.deepEqual(bankFor(pl.data(), "g_eti").map((x) => x.title), ["fix map zoom"]);

// schedule: leaves the bank, becomes a dated session, in one step
const s = sessionFromBankItem(pl.data(), a, "2026-12-22", 45);
assert.equal(s.goalId, "g_coath"); assert.equal(s.title, "dark mode"); assert.equal(s.fromBank, a.id);
const saved = pl.scheduleBank(a.id, s);
await saved.saved;
assert.equal(pl.data().bank.length, 2);
assert.ok(!f.store.planner.bank[a.id]);
assert.ok(f.store["planner_2026-12"].sessions[s.id], "the session is in its month");
assert.equal(pl.data().sessions.find((x) => x.id === s.id).duration, 45);
assert.equal(pl.scheduleBank("pb_missing", s), null);

// delete
assert.ok(pl.remove("bank", b.id));
assert.equal(pl.data().bank.length, 1);
console.log("bank tests passed");
