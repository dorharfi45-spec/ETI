// The one-time move of the Planner's data out of the ETI app (plan v2, Phase 1, stage 1b).
// Pure functions: given ETI's store.planner (+ store.order) as it is in the cloud record sync/main, say what is
// copied, what is left out on purpose and why, and check a copy against it afterwards. No storage here.
//
// Left out (owner, 2026-12-15, Q2): the old business plans — goals with business: true, their tasks (sessions
// whose goal is one of them, or that carry a stage / person of a business plan), business events, and the
// people list. Everything is in the backup file before anything is written.

import { LISTS, MAIN_ID, buildRecords } from "./planner-data.js";

const KNOWN = ["events", "sessions", "templates", "goals", "dayFormats", "daySettings", "people", "kinds", "kindsSeeded"];
const ORDER_KEYS = { plTemplates: "templates", plFormats: "dayFormats", plGoals: "goals" };

export function planMove(pl, order) {
  const problems = [], warnings = [];
  if (!pl || typeof pl !== "object") return { problems: ["There is no Planner data in the cloud record."], warnings, lists: null };
  Object.keys(pl).forEach((k) => { if (KNOWN.indexOf(k) < 0) problems.push("Unknown Planner part \"" + k + "\": not copied by this tool (it is in the backup). Claude must look at it first."); });
  const arr = (k) => (Array.isArray(pl[k]) ? pl[k] : []);
  ["events", "sessions", "templates", "goals", "dayFormats", "kinds", "people"].forEach((k) => {
    if (pl[k] !== undefined && !Array.isArray(pl[k])) problems.push("\"" + k + "\" is not a list.");
  });

  const bizGoals = new Set(arr("goals").filter((g) => g && g.business === true).map((g) => g.id));
  const isBizSession = (s) => bizGoals.has(s.goalId) || !!s.stageId || !!s.person;
  const left = {
    goals: arr("goals").filter((g) => bizGoals.has(g.id)),
    sessions: arr("sessions").filter(isBizSession),
    events: arr("events").filter((e) => e.business === true),
    people: arr("people"),
  };
  const lists = {
    templates: arr("templates"), dayFormats: arr("dayFormats"), kinds: arr("kinds"),
    goals: arr("goals").filter((g) => !bizGoals.has(g.id)),
    sessions: arr("sessions").filter((s) => !isBizSession(s)),
    events: arr("events").filter((e) => e.business !== true),
    daySettings: Object.assign({}, pl.daySettings),
    order: {},
  };
  if (pl.kindsSeeded) lists.daySettings.kindsSeeded = pl.kindsSeeded;   // ETI's "starting kinds were made" mark
  Object.keys(ORDER_KEYS).forEach((k) => {
    if (order && Array.isArray(order[k])) lists.order[ORDER_KEYS[k]] = order[k].filter((id) => !bizGoals.has(id));
  });

  // what personal goals still point at a business plan (those links will point at nothing)
  lists.goals.forEach((g) => {
    ["parentIds", "reqGoals"].forEach((f) => (g[f] || []).forEach((id) => {
      if (bizGoals.has(id)) warnings.push("The goal \"" + (g.title || g.id) + "\" links to the business plan " + id + " (" + f + "); that link will point at nothing.");
    }));
  });

  // the new records can be built (ids, dates, nested lists, sizes)
  let records = null;
  try {
    records = buildRecords(lists, 0);
    Object.keys(records).forEach((id) => {
      const kb = Math.round(JSON.stringify(records[id]).length / 1024);
      if (kb > 900) problems.push("The record " + id + " would be " + kb + " KB (Firebase allows about 1000).");
    });
  } catch (e) { problems.push(e.message); }

  const counts = {};
  LISTS.forEach((k) => { counts[k] = { before: arr(k).length, left: (left[k] || []).length, move: lists[k].length }; });
  counts.people = { before: arr("people").length, left: left.people.length, move: 0 };
  counts.sessions.undated = lists.sessions.filter((s) => !s.date).length;
  return { problems, warnings, lists, left, counts, months: records ? Object.keys(records[MAIN_ID].months).sort() : [] };
}

// After the copy: compare what the new records hold with what was meant to be copied. Items must be identical
// apart from `u` (when it was written). Returns { ok, rows: [{list, want, got}], diffs: [text] }.
export function checkMove(lists, data) {
  const diffs = [], rows = [];
  const strip = (x) => { const c = Object.assign({}, x); delete c.u; return c; };
  const same = (a, b) => JSON.stringify(sorted(a)) === JSON.stringify(sorted(b));
  LISTS.forEach((k) => {
    const want = lists[k] || [], got = data[k] || [], byId = new Map(got.map((x) => [x.id, x]));
    rows.push({ list: k, want: want.length, got: got.length });
    want.forEach((w) => {
      const g = byId.get(w.id);
      if (!g) diffs.push(k + " " + w.id + " is missing");
      else if (!same(strip(JSON.parse(JSON.stringify(w))), strip(g))) diffs.push(k + " " + w.id + " differs");
    });
    if (got.length !== want.length) diffs.push(k + ": " + got.length + " in the new records, " + want.length + " meant");
  });
  if (!same(lists.daySettings || {}, data.daySettings || {})) diffs.push("day settings differ");
  if (!same(lists.order || {}, data.order || {})) diffs.push("saved order differs");
  return { ok: !diffs.length, rows, diffs };
}
// Firestore hands maps back with their keys in another order: compare with sorted keys
function sorted(v) {
  if (Array.isArray(v)) return v.map(sorted);
  if (v && typeof v === "object") { const o = {}; Object.keys(v).sort().forEach((k) => { o[k] = sorted(v[k]); }); return o; }
  return v;
}
