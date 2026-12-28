// Planner logic shared by the Coath side panel, the full Planner app and mobile Coath.
// Pure functions: no storage, no screen. `d` is the planner data as lists, the same shape ETI keeps in
// store.planner: { sessions, events, templates, dayFormats, goals, kinds, daySettings, order }.
// Ported from ETI/Files/detabase.html (PLANNER section); the goal / XP numbers must stay identical to it.

// ---- time ----
const pad2 = (n) => (n < 10 ? "0" : "") + n;
export function toISODate(dt) { return dt.getFullYear() + "-" + pad2(dt.getMonth() + 1) + "-" + pad2(dt.getDate()); }
export function fromISODate(s) { const p = s.split("-").map(Number); return new Date(p[0], p[1] - 1, p[2]); }
export function addDays(dt, n) { const r = new Date(dt); r.setDate(r.getDate() + n); return r; }
export function timeToMin(t) { const p = (t || "0:0").split(":").map(Number); return p[0] * 60 + (p[1] || 0); }
export function minToTime(m) { m = ((Math.round(m) % 1440) + 1440) % 1440; return pad2(Math.floor(m / 60)) + ":" + pad2(m % 60); }
export function monthOf(date) { return String(date).slice(0, 7); }            // "2026-12-15" -> "2026-12"
export const DAY_END = 24 * 60;

// ids: same form as ETI's uid() (prefix + letters/digits), so they are safe as Firebase field names
export function uid(pfx) { return pfx + Math.random().toString(36).slice(2, 8) + Date.now().toString(36).slice(-3); }

// ---- lookups ----
const byId = (list, id) => (id ? list.find((x) => x.id === id) || null : null);
export function goalById(d, id) { return byId(d.goals, id); }

// ---- the day ----
export function dayStartMin(d) { return timeToMin((d.daySettings && d.daySettings.startHour) || "06:00"); }
// The owner's day (plan 2026-12-28): it runs 24 hours from daySettings.startHour and is named by the date it STARTS on. With 07:00,
// 02:00 on the 29th is still the 28th. Used by Today, sessions, targets, progress and "late"; the Calendar page keeps normal dates.
// Changing the setting changes no saved session: its time is shared out over the days when it is counted (session-logic dayPieces).
export function dayOf(d, ms) {
  const t = new Date(ms), date = toISODate(t);
  return t.getHours() * 60 + t.getMinutes() < dayStartMin(d) ? toISODate(addDays(fromISODate(date), -1)) : date;
}
export function todayOf(d, now) { return dayOf(d, now == null ? Date.now() : now); }
// the owner's day an event belongs to (events are saved with their normal date), and back: the normal date of a time on one of his days
export function eventDay(d, e) { return e.time && timeToMin(e.time) < dayStartMin(d) ? toISODate(addDays(fromISODate(e.date), -1)) : e.date; }
export function dateOnDay(d, day, time) { return time && timeToMin(time) < dayStartMin(d) ? toISODate(addDays(fromISODate(day), 1)) : day; }
// one day's events in the order they happen; plain = by normal dates (a day opened from the Calendar page)
export function eventsOfDay(d, day, plain) {
  const key = (e) => e.date + " " + (e.time || "99:99");
  return d.events.filter((e) => e.type !== "deadline" && (plain ? e.date : eventDay(d, e)) === day).sort((a, b) => (key(a) < key(b) ? -1 : key(a) > key(b) ? 1 : 0));
}
// ---- goals ----
export function goalMode(g) { return g.mode || (g.long ? "long" : "short"); }
export function shortGoalsOf(d, parentId) { return d.goals.filter((x) => goalMode(x) === "short" && (x.parentIds || []).indexOf(parentId) >= 0); }
export function skillsList(d) { return d.goals.filter((g) => goalMode(g) === "skill"); }

// XP = minutes of done sessions. Calendar sessions were deleted in plan 2026-12-20: what a skill had earned from them
// was kept on the skill as `frozenXp` first (skills are frozen until the bubble-up plan); sessions still there add to it.
export function skillDirectXp(d, skillId) {
  const sk = goalById(d, skillId);
  let total = (sk && sk.frozenXp) || 0;
  d.sessions.forEach((s) => {
    if (!s.done || !s.goalId) return;
    const g = goalById(d, s.goalId);
    if (!g) return;
    if (g.id === skillId || (g.parentIds || []).indexOf(skillId) >= 0) total += s.duration || 0;
  });
  return total;
}
export const BORROW_CAP = 3;          // XP borrowed from component skills is at most 3 x the skill's own
export function skillXp(d, skillId, seen) {
  seen = seen || {};
  if (seen[skillId]) return 0;
  seen[skillId] = 1;
  const direct = skillDirectXp(d, skillId), sk = goalById(d, skillId);
  let borrowed = 0;
  if (sk && sk.components) sk.components.forEach((c) => {
    if (!c || !c.weight || !c.skillId) return;
    borrowed += skillXp(d, c.skillId, seen) * (c.weight / 100);
  });
  return Math.round(direct + Math.min(borrowed, direct * BORROW_CAP));
}
export function xpForLevel(n) { return n <= 1 ? 0 : 60 * (n - 1) * n; }
export function levelForXp(xp) { let n = 1; while (xpForLevel(n + 1) <= xp) n++; return n; }
export function progressAtXp(xp) {
  const lvl = levelForXp(xp), cur = xpForLevel(lvl), next = xpForLevel(lvl + 1);
  return { xp, level: lvl, into: xp - cur, need: next - cur, pct: next - cur ? Math.round((xp - cur) / (next - cur) * 100) : 0 };
}
export const TOTAL_BASE = 240, TOTAL_TAIL = 0.4;
export function totalSkillXp(d) {
  const xps = skillsList(d).map((s) => skillDirectXp(d, s.id));
  const sum = xps.reduce((t, x) => t + x, 0);
  let total = 0;
  xps.forEach((x) => { const soft = TOTAL_BASE + (sum - x); total += x <= soft ? x : soft + (x - soft) * TOTAL_TAIL; });
  return Math.round(total);
}

// progress (plan 2026-12-20, Part 2): short = its steps done / all (no steps: its done tick); long = mean of its
// short goals; skill = its level (XP from old done sessions: frozen, owner 2026-12-21)
export function goalProgress(d, g) {
  const m = goalMode(g);
  if (m === "skill") { const p = progressAtXp(skillXp(d, g.id)); p.mode = "skill"; return p; }
  if (m === "long") {
    const kids = shortGoalsOf(d, g.id);
    if (!kids.length) return { mode: "long", total: 0, done: 0, pct: 0, kids: 0 };
    let sum = 0, complete = 0;
    kids.forEach((k) => { const p = goalProgress(d, k).pct; sum += p; if (p >= 100) complete++; });
    return { mode: "long", total: kids.length, done: complete, pct: Math.round(sum / kids.length), kids: kids.length };
  }
  const steps = g.steps || [];
  if (!steps.length) { const done = g.done ? 1 : 0; return { mode: "short", total: 0, done, pct: done * 100 }; }
  const done = steps.filter((x) => stepProgress(d, x).complete).length;
  return { mode: "short", total: steps.length, done, pct: Math.round(done / steps.length * 100) };
}
// ---- plan tasks, and goal steps made of tasks (plan 2026-12-21-goals-link-business-work.md) ----
// A plan's tasks come from Coath's tasks copy (sync/coath-tasks) + the ticks waiting for Coath on the PC. A tick newer than
// the task's last change (doneAt) shows instead of the copy's value, `pending` while Coath hasn't taken it (the phone's rule).
export function planTasks(tasksCopy, ticks) {
  const plans = {}; ((tasksCopy && tasksCopy.plans) || []).forEach((p) => { plans[p.id] = p; });
  return ((tasksCopy && tasksCopy.tasks) || []).map((t) => {
    const k = ticks && ticks[t.id], p = plans[t.plan];
    const out = Object.assign({}, t, { identityId: (p && p.product) || t.product || "" });
    return k && k.at > (t.doneAt || 0) ? Object.assign(out, { done: !!k.done, pending: !!k.done !== !!t.done }) : out;
  });
}
// d.taskState = { tasksCopy (parsed), ticks } is given by the app (planner-data.js setTaskSource); without it a linked
// task is unknown (not done, not "gone"). The last result is kept while the copy and the ticks are the same objects.
let memo = { copy: null, ticks: null, list: [] };
function planTasksOf(ts) {
  if (memo.copy !== ts.tasksCopy || memo.ticks !== ts.ticks) memo = { copy: ts.tasksCopy, ticks: ts.ticks, list: planTasks(ts.tasksCopy, ts.ticks) };
  return memo.list;
}
const planForm = (t) => ({ source: "plan", id: t.id, title: t.name || "", done: !!t.done, pending: !!t.pending, planName: t.planName || "", stageName: t.stageName || "", identityId: t.identityId || "" });
const bankForm = (x) => ({ source: "bank", id: x.id, title: x.title || "", done: !!x.done, area: x.area || "personal", identityId: x.identityId || "" });
// A task by its id, wherever it is now: a task keeps its id when it moves between the bank and a plan (plan 2026-12-22, stage 1).
// In both for a moment (a move under way) = the plan's. → the task's form, or null
export function findTask(d, id) {
  const ts = d.taskState, t = ts && ts.tasksCopy ? planTasksOf(ts).find((x) => x.id === id) : null;
  if (t) return planForm(t);
  const x = (d.bank || []).find((b) => b.id === id);
  return x ? bankForm(x) : null;
}
// the bank items that are not (also) a plan's task: every list of bank tasks starts from these
export function bankOnly(d, tasksCopy) {
  const inPlan = new Set(((tasksCopy && tasksCopy.tasks) || []).map((t) => t.id));
  return (d.bank || []).filter((x) => !inPlan.has(x.id));
}
// One of a step's items → { tasks: [{ source: "bank" | "plan", id, title, done, ... }], gone (what it pointed at is deleted), unknown (Coath's copy not here yet) }
// item = { kind: "bank" | "task" (one task, looked up by id: which of the two only says where it was when added) | "stage" (a plan's
//   stage: all its tasks, also later ones), id }
export function resolveItem(d, it) {
  const ts = d.taskState, copy = ts && ts.tasksCopy;
  if (it.kind !== "stage") { const t = findTask(d, it.id); return t ? { tasks: [t] } : copy ? { tasks: [], gone: true } : { tasks: [], unknown: true }; }
  if (!copy) return { tasks: [], unknown: true };
  const all = planTasksOf(ts);
  const there = (copy.plans || []).some((p) => (p.stages || []).some((s) => s.id === it.id));
  return there ? { tasks: all.filter((t) => t.stage === it.id).map(planForm) } : { tasks: [], gone: true };
}
// a step's tasks, each once (the same task in two items counts once)
export function stepTasks(d, step) {
  const seen = new Set(), out = [];
  (step.items || []).forEach((it) => resolveItem(d, it).tasks.forEach((t) => { const k = t.source + ":" + t.id; if (!seen.has(k)) { seen.add(k); out.push(t); } }));
  return out;
}
// a step's progress: a step with tasks = done when every one is done (a deleted or empty link keeps it open); a step
// without any = its own tick (g.steps [{ id, text, done, items? }])
export function stepProgress(d, step) {
  const items = step.items || [];
  if (!items.length) return { linked: false, total: 0, done: step.done ? 1 : 0, complete: !!step.done, gone: 0 };
  const tasks = stepTasks(d, step), done = tasks.filter((t) => t.done).length;
  const rs = items.map((it) => resolveItem(d, it)), bad = rs.some((r) => r.gone || r.unknown || !r.tasks.length);
  return { linked: true, total: tasks.length, done, complete: !bad && tasks.length > 0 && done >= tasks.length, gone: rs.filter((r) => r.gone).length };
}
export function goalIsComplete(d, g) { return !!g && (!!g.done || goalProgress(d, g).pct >= 100); }
// ---- goal stages ----
// planner list "stages" [{ id, title, done }] in their saved order; a short goal's stageId puts it in one;
// daySettings.currentStage = the current one (else the first not done)
export function stageGoals(d, stageId) { return d.goals.filter((g) => goalMode(g) === "short" && g.stageId === stageId); }
export function currentStage(d) {
  const st = d.stages || [], pick = d.daySettings && d.daySettings.currentStage;
  return st.find((s) => s.id === pick) || st.find((s) => !s.done) || null;
}
// the goals worked on now: the current stage's short goals that are not finished (rings, Working on now, Study)
export function currentGoals(d) { const s = currentStage(d); return s ? stageGoals(d, s.id).filter((g) => !goalIsComplete(d, g)) : []; }
