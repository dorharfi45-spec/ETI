// The shared planner data layer: one copy of the planner in the owner's Firebase, used by the Coath side
// panel, the full Planner app and mobile Coath. Design: Coath/docs/plans/2026-12-15-planner-phase1.md.
//
// Records (Firestore, collection "sync", the same place ETI already syncs to):
//   sync/planner          { v, templates:{id:item}, dayFormats:{}, goals:{}, kinds:{}, sessions:{} (undated only),
//                           bank:{} (the task bank), stages:{} (goal stages), workouts:{}, sessionKinds:{},
//                           targetPresets:{} (saved day targets), checklists:{} (a task's tick-off list, id = the task's), daySettings:{} (also currentStage, running = the live
//                           session), order:{templates:[ids], dayFormats:[], goals:[], stages:[], workouts:[],
//                           sessionKinds:[], targetPresets:[]}, months:{"YYYY-MM": true} }
//   sync/planner_YYYY-MM  { sessions:{id:item}, events:{id:item}, sessionLog:{id:item}, dayTargets:{id:item} }
//                         (dated items of that month)
// Plan 2026-12-21 (progress window) added dayTargets / targetPresets: shapes in progress-logic.js.
// Plan 2026-12-20 (task bank, goal stages, live sessions) added bank / stages / workouts / sessionKinds / sessionLog;
// their shapes and rules are in bank-logic.js, goal-logic.js and session-logic.js.
// Every item is written alone (field path "<list>.<id>"), stamped with u = when it changed, so two devices
// never overwrite each other's other items; the same item changed on two devices: the later write wins.
// Offline: Firestore's own cache keeps the data and queues writes (see firebase.js); this file doesn't care.
//
// `fs` = the Firestore functions { doc, onSnapshot, writeBatch, deleteField } (the real SDK or the test fake).

import { monthOf, uid } from "./planner-logic.js";

export const LISTS = ["sessions", "events", "templates", "dayFormats", "goals", "kinds", "bank", "stages", "workouts", "sessionKinds", "sessionLog", "dayTargets", "targetPresets", "checklists"];
export const ORDERED = ["templates", "dayFormats", "goals", "stages", "workouts", "sessionKinds", "targetPresets"];   // lists with a saved order
const PREFIX = { events: "pe_", sessions: "ps_", bank: "pb_", stages: "pst_", workouts: "pw_", sessionKinds: "psk_", sessionLog: "plg_", dayTargets: "pdt_", targetPresets: "ptp_" };
const ID_OK = /^\w+$/;                       // letters, digits, _ : safe inside a field path
const MONTH_OK = /^\d{4}-\d{2}$/;
const DATE_OK = /^\d{4}-\d{2}-\d{2}$/;
export const MAIN_ID = "planner";
export const monthId = (ym) => "planner_" + ym;

// which record an item lives in: dated sessions, events, session log entries and day targets in their month ("YYYY-MM"), the rest in "main"
export function placeOf(list, item) {
  if (list === "events" || list === "sessionLog" || list === "dayTargets" || (list === "sessions" && item.date)) {
    if (!DATE_OK.test(String(item.date))) throw new Error("planner: bad date " + item.date);
    return monthOf(item.date);
  }
  return "main";
}

// Whole records from the planner as lists (the one-time move from ETI writes these in one batch).
// Returns { "<record id in sync/>": data }. Every item is checked (ids, dates, cleanItem) and stamped u = at.
export function buildRecords(lists, at) {
  const main = { v: 1, daySettings: cleanItem(lists.daySettings || {}), order: cleanItem(lists.order || {}), months: {} };
  const out = { [MAIN_ID]: main };
  LISTS.forEach((list) => {
    (lists[list] || []).forEach((item) => {
      if (!ID_OK.test(String(item.id))) throw new Error("planner: bad id in " + list + ": " + item.id);
      const place = placeOf(list, item);
      const rec = place === "main" ? main : (out[monthId(place)] = out[monthId(place)] || {});
      if (place !== "main") main.months[place] = true;
      rec[list] = rec[list] || {};
      if (rec[list][item.id]) throw new Error("planner: the id " + item.id + " is twice in " + list);
      rec[list][item.id] = Object.assign(cleanItem(item), { u: at });
    });
  });
  return out;
}

// Firestore refuses undefined values and arrays inside arrays: check before sending, so a bad item fails here
export function cleanItem(item) {
  const out = JSON.parse(JSON.stringify(item));
  (function walk(v, inArray) {
    if (Array.isArray(v)) { if (inArray) throw new Error("planner: arrays inside arrays can't be saved"); v.forEach((x) => walk(x, true)); }
    else if (v && typeof v === "object") Object.keys(v).forEach((k) => walk(v[k], false));
  })(out, false);
  return out;
}

export function createPlanner({ fs, db, now = () => Date.now() }) {
  const mainRef = fs.doc(db, "sync", MAIN_ID);
  const monthRef = (ym) => fs.doc(db, "sync", monthId(ym));
  const docs = { main: null, months: {} };   // last snapshot data of each record
  const unsubs = {}, listeners = new Set(), errorListeners = new Set(), sending = new Set();
  let view = null, closed = false, mainSeen = false, readyDone, taskSource = null;
  const ready = new Promise((r) => { readyDone = r; });

  function changed() {
    view = null;
    if (!readyDone) listeners.forEach((fn) => { try { fn(); } catch (e) { console.error(e); } });
    else checkReady();
  }
  function checkReady() {
    if (!mainSeen) return;
    const want = Object.keys((docs.main && docs.main.months) || {});
    if (want.every((ym) => ym in docs.months)) { const r = readyDone; readyDone = null; r(); changed(); }
  }
  function watchMonth(ym) {
    if (unsubs[ym] || !MONTH_OK.test(ym)) return;
    unsubs[ym] = fs.onSnapshot(monthRef(ym), (snap) => {
      docs.months[ym] = snap.exists() ? snap.data() : {};
      changed();
    }, (e) => console.error("planner month " + ym, e));
  }
  unsubs.main = fs.onSnapshot(mainRef, (snap) => {
    docs.main = snap.exists() ? snap.data() : null;
    mainSeen = true;
    Object.keys((docs.main && docs.main.months) || {}).forEach(watchMonth);
    changed();
  }, (e) => console.error("planner main", e));

  // ---- reading: the planner as lists, the shape ETI and planner-logic.js use ----
  function data() {
    if (view) return view;
    const m = docs.main || {}, vals = (o) => Object.values(o || {});
    const v = {
      templates: vals(m.templates), dayFormats: vals(m.dayFormats), goals: vals(m.goals), kinds: vals(m.kinds),
      sessions: vals(m.sessions), events: [],
      bank: vals(m.bank), stages: vals(m.stages), workouts: vals(m.workouts), sessionKinds: vals(m.sessionKinds), sessionLog: [], dayTargets: [], targetPresets: vals(m.targetPresets), checklists: vals(m.checklists),
      daySettings: Object.assign({}, m.daySettings), order: Object.assign({}, m.order),
    };
    Object.keys(docs.months).sort().forEach((ym) => {
      const md = docs.months[ym] || {};
      v.sessions.push(...vals(md.sessions)); v.events.push(...vals(md.events)); v.sessionLog.push(...vals(md.sessionLog)); v.dayTargets.push(...vals(md.dayTargets));
    });
    ORDERED.forEach((k) => {                                         // saved order first, the rest by when made
      const rank = {}; (v.order[k] || []).forEach((id, i) => { rank[id] = i; });
      v[k].sort((a, b) => (a.id in rank ? rank[a.id] : 1e9) - (b.id in rank ? rank[b.id] : 1e9));
    });
    // Coath's plan tasks and ticks for goal steps made of tasks (planner-logic.js resolveItem): read live, never cached here
    Object.defineProperty(v, "taskState", { get: () => (taskSource ? taskSource() : null), enumerable: false });
    view = v;
    return v;
  }
  function whereNow(list, id) {
    if (docs.main && docs.main[list] && docs.main[list][id]) return "main";
    return Object.keys(docs.months).find((ym) => docs.months[ym] && docs.months[ym][list] && docs.months[ym][list][id]) || null;
  }
  const refOf = (place) => (place === "main" ? mainRef : monthRef(place));

  // ---- writing ----
  // A write shows at once (Firestore's local cache fires the snapshot); the cloud's answer comes later —
  // offline only once the connection is back. So nothing waits for it: send() keeps it in `sending`
  // (flushed() = all sent) and reports a refusal to onError (e.g. the database rules said no).
  // Returns a promise of true (the cloud has it) / false (refused), for callers that keep their own
  // list of unsent changes (ETI's outbox): put() hands it back as the item's `saved`.
  function send(b, what) {
    const p = b.commit().then(() => true, (e) => {
      console.error("planner: " + what + " not saved", e);
      errorListeners.forEach((fn) => { try { fn(e, what); } catch (x) { console.error(x); } });
      return false;
    }).finally(() => sending.delete(p));
    sending.add(p);
    return p;
  }
  function checkList(list) {
    if (closed) throw new Error("planner: closed");
    if (LISTS.indexOf(list) < 0) throw new Error("planner: unknown list " + list);
  }
  // save one item (new or changed), replacing it whole; returns the saved copy at once, with a hidden
  // `saved` promise (true once the cloud has it)
  function put(list, item) {
    checkList(list);
    const it = cleanItem(Object.assign({}, item, { id: item.id || uid(PREFIX[list] || "pl_") }));
    if (!ID_OK.test(it.id)) throw new Error("planner: bad id " + it.id);
    it.u = now();
    const place = placeOf(list, it), was = whereNow(list, it.id), b = fs.writeBatch(db);
    if (was && was !== place) b.update(refOf(was), list + "." + it.id, fs.deleteField());
    b.set(refOf(place), {}, { merge: true });                       // the record exists before the update
    b.update(refOf(place), list + "." + it.id, it);
    if (place !== "main") { b.set(mainRef, { months: { [place]: true } }, { merge: true }); watchMonth(place); }
    Object.defineProperty(it, "saved", { value: send(b, list + " " + it.id) });
    return it;
  }
  // several items one after another (a day format: its sessions and events)
  function putMany(items) {                     // [[list, item], ...]
    return items.map(([list, item]) => put(list, item));
  }
  // delete one item: false if it isn't there, else the promise of the cloud's answer (as `saved`)
  function remove(list, id) {
    checkList(list);
    const was = whereNow(list, id);
    if (!was) return false;
    const b = fs.writeBatch(db);
    b.update(refOf(was), list + "." + id, fs.deleteField());
    return send(b, "delete " + list + " " + id);
  }
  // day settings: the keys given are set, the others kept; returns the promise of the cloud's answer
  function setSettings(patch) {
    if (closed) throw new Error("planner: closed");
    const b = fs.writeBatch(db);
    b.set(mainRef, { daySettings: cleanItem(patch) }, { merge: true });
    return send(b, "day settings");
  }
  // the live session (session-logic.js): replaced whole, never merged (a merge would keep fields of the last
  // one, e.g. its workout); null = none running. Returns the promise of the cloud's answer.
  function setRunning(run) {
    if (closed) throw new Error("planner: closed");
    const b = fs.writeBatch(db);
    b.set(mainRef, {}, { merge: true });
    b.update(mainRef, "daySettings.running", run ? cleanItem(run) : null);
    return send(b, "running session");
  }
  function setOrder(list, ids) {
    if (ORDERED.indexOf(list) < 0) throw new Error("planner: no order for " + list);
    const b = fs.writeBatch(db);
    b.set(mainRef, {}, { merge: true });
    b.update(mainRef, "order." + list, ids.slice());
    return send(b, "order of " + list);
  }

  return {
    ready,                                   // resolves once the main record and every month have arrived
    data,                                    // the planner as lists (don't change what it returns; d.taskState = setTaskSource's answer)
    setTaskSource(fn) { taskSource = fn; },
    refresh() { if (!closed) changed(); },   // tell the listeners something outside the records changed (Coath's copies: see setTaskSource)  // fn() → { tasksCopy (parsed), ticks } = Coath's copies (shared/coath-copies.js), so goal steps can see their tasks
    get: (list, id) => (data()[list] || []).find((x) => x.id === id) || null,
    put, putMany, remove, setSettings, setRunning, setOrder,
    onChange(fn) { listeners.add(fn); return () => listeners.delete(fn); },
    onError(fn) { errorListeners.add(fn); return () => errorListeners.delete(fn); },
    flushed: () => Promise.all([...sending]),   // resolves when every write so far has reached the cloud
    get unsent() { return sending.size; },
    close() { closed = true; Object.values(unsubs).forEach((u) => u && u()); listeners.clear(); },
  };
}
