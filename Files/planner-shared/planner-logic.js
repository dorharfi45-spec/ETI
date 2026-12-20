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
export function today() { return toISODate(new Date()); }
export function monthOf(date) { return String(date).slice(0, 7); }            // "2026-12-15" -> "2026-12"
export const DAY_END = 24 * 60;

// ids: same form as ETI's uid() (prefix + letters/digits), so they are safe as Firebase field names
export function uid(pfx) { return pfx + Math.random().toString(36).slice(2, 8) + Date.now().toString(36).slice(-3); }

// ---- lookups ----
const byId = (list, id) => (id ? list.find((x) => x.id === id) || null : null);
export function goalById(d, id) { return byId(d.goals, id); }
export function templateById(d, id) { return byId(d.templates, id); }

// ---- sessions of a day ----
export function dayStartMin(d) { return timeToMin((d.daySettings && d.daySettings.startHour) || "06:00"); }
export function sessionsOn(d, date) {
  return d.sessions.filter((s) => s.date === date).sort((a, b) => timeToMin(a.start) - timeToMin(b.start));
}
export function eventsOn(d, date) {
  return d.events.filter((e) => e.date === date).sort((a, b) => timeToMin(a.time) - timeToMin(b.time));
}
// where the next session of a day goes: right after the day's last session, or at day start
export function stackCursorMin(d, date) {
  let latest = dayStartMin(d);
  d.sessions.filter((s) => s.date === date).forEach((s) => {
    const end = timeToMin(s.start) + (s.duration || 30);
    if (end > latest) latest = end;
  });
  return latest;
}
export function nextStackStart(d, date) { return minToTime(Math.min(stackCursorMin(d, date), DAY_END - 15)); }

const freshChecklist = (list) => (list || []).map((c) => ({ id: uid("chk_"), text: c.text, done: false }));

// a new session from a saved session type (ETI addTemplateInstance); not saved here
export function sessionFromType(d, type, date, goalId) {
  return {
    id: uid("ps_"), date, start: nextStackStart(d, date), duration: type.duration || 60,
    title: "", checklist: freshChecklist(type.defaultChecklist), notes: "",
    goalId: goalId || type.goalId || null, templateId: type.id, taskId: type.taskId || null, done: false,
  };
}
// the sessions and events a day format puts on a day (ETI applyFormatToDate); sessions stack after the
// day's last one and spill past midnight onto the next day. Not saved here.
export function itemsFromFormat(d, fmt, date) {
  const sessions = [], events = [];
  let cursor = stackCursorMin(d, date);
  (fmt.blocks || []).forEach((b) => {
    if (b.kind === "event") {
      events.push({ id: uid("pe_"), date, time: b.time || "09:00", title: b.title || "Event", desc: b.desc || "" });
      return;
    }
    const dur = b.duration || 60, off = Math.floor(cursor / 1440);
    sessions.push({
      id: uid("ps_"), date: off ? toISODate(addDays(fromISODate(date), off)) : date, start: minToTime(cursor),
      duration: dur, title: b.title || "", checklist: freshChecklist(b.checklist), notes: "",
      goalId: null, templateId: b.templateId || null, taskId: null, done: false,
    });
    cursor += dur;
  });
  return { sessions, events };
}
export function sessionTypeName(d, s) { const t = s && s.templateId ? templateById(d, s.templateId) : null; return t ? t.title || "" : ""; }
export function sessionDisplayTitle(d, s) {
  if (s.title && String(s.title).trim()) return s.title;
  const ty = sessionTypeName(d, s);
  if (ty) return ty;
  const g = goalById(d, s.goalId);
  return g && g.title ? g.title : "Session";
}

// ---- goals ----
export function goalMode(g) { return g.mode || (g.long ? "long" : "short"); }
export function shortGoalsOf(d, parentId) { return d.goals.filter((x) => goalMode(x) === "short" && (x.parentIds || []).indexOf(parentId) >= 0); }
export function skillsList(d) { return d.goals.filter((g) => goalMode(g) === "skill"); }

// XP = minutes of done sessions
export function skillDirectXp(d, skillId) {
  let total = 0;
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
  const done = steps.filter((x) => x.done).length;
  return { mode: "short", total: steps.length, done, pct: Math.round(done / steps.length * 100) };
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
