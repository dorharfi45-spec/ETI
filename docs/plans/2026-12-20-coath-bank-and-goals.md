# Coath Planner: task bank, simpler goals, live sessions

A plan to run with Claude Code on the PC, inside the **Coath** project (the Planner app, the task manager and
the shared planner code live there, not in ETI). Written 2026-12-20 from a phone session that could not see Coath.

How to use it: open Claude Code in the Coath folder and say
"Read ETI/docs/plans/2026-12-20-coath-bank-and-goals.md and do it part by part. Show me the plan for each part before you change code."

Words used in this plan:
- **Task bank**: every task, in two sections, Business and Personal (Part 1).
- **Step**: a small item inside one short-term goal, ticked off when done (the goal's progress bar).
- **Stage (goals)**: a phase of the goal roadmap; holds short-term goals. One stage is the current one.
- **Long-term goal**: a group of short-term goals. Nothing else.
- **Goal bank**: short-term goals that are not in any stage yet.
- **Business plan / plan stage**: the business plans and their stages that already exist in Coath's task manager.
- **Identity**: what a task or plan is *about*. For now the only identities are the **products** (ETI, Coath, …);
  later more identity types can be added (management, marketing, maintenance — when those Coath pages exist).
- **Session**: a live, timed piece of work started with **Start session** (Part 3). Not a calendar block any more.
- **Calendar**: only **events** (appointments at a set time) and **deadlines**.

---

## Part 0 — Before anything: read and back up

1. Read the current code: the shared `planner-logic.js` / `planner-data.js` (Coath/shared); the Planner app's
   calendar, saved sessions (templates), day formats, goal page (tree, lines, unlocks); the side panel; the task
   manager's business plans, their stages and tasks; product pages. Write a short list of every place that reads
   `goalId` on sessions, `parentIds`, `targetCount`, `components`, `current`, `business`, templates, day formats,
   unlocks or tree lines, and how business-plan tasks are stored.
2. Back up the Firestore planner records (`sync/planner`, every `sync/planner_YYYY-MM`) and the task manager's
   records to a dated JSON file. Nothing in this plan deletes old data; old fields are only no longer used.

## Part 1 — Task bank

### What it is
One place for every task, called **Task bank**, with two sections:
- **Personal**: all personal tasks and errands. A flat list (optional simple categories later if wanted).
- **Business**: all business tasks, grouped as:
  - **By plan**: tasks that belong to a business plan, under *plan → stage*. These are the tasks of the business
    plans' stages in the task manager — the bank shows them, it does not copy them (one task, one place in the data).
  - **Unattached**: tasks not in any plan. Each still has an **identity** (a product for now). Grouped by identity.
- Quick add: title + Business/Personal; for Business, an identity (and optionally a plan + stage).
- **Identity filter**: the same filter (pick one or more identities) in the task manager, the Planner's task bank and
  the Business session screen; it shows every task with that identity, in plans and unattached.
- Moving an unattached task into a plan stage (and back) is a drag or a menu choice.
- This is where "add to the tasks …" ideas go.

### Data
- The data-layer start is already written and tested, in ETI's copy of the shared files on ETI's branch
  `claude/peaceful-sagan-jkomyy` (commit "Planner: task bank data layer"): a `bank` list in `sync/planner`,
  helpers in `planner-logic.js`, tests in `Files/planner-shared/test/bank.test.mjs`. Apply it to Coath/shared
  (the original) and make ETI's copy match again (Coath's copy-compare test must pass).
- Change it to the new shape: a bank item `{ id, title, notes, area: "business" | "personal", identityId, planId,
  planStageId, done, doneAt, created, due? }`. `identityId` for unattached business tasks; `planId`/`planStageId`
  when it belongs to a plan. Read Part 0 first: if business-plan tasks already live in the task manager's own
  records, the bank should **read those** for "By plan" and only store unattached + personal tasks itself.
- `identities`: one list `{ id, name, type, color }`, with `type: "product"` for every entry for now. Other types
  (management, marketing, maintenance) get added later without any change to tasks or filters.
  A **business plan has an identity**; its tasks take the plan's identity (a task only stores its own when it is
  unattached). So one filter covers plans and unattached tasks alike, and an identity is set once per plan.
  Check in Part 0 whether Coath already has a products list to start this from.
- **Drop** `scheduleBank` / `sessionFromBankItem` (tasks no longer become calendar sessions, see Part 3).
  Instead: tasks are ticked off during a session; a task with a `due` date shows as a **deadline** on the calendar.

### Screens
- Planner app: **Task bank** screen with the Business / Personal sections and the groups above.
- Coath task manager: the same bank as a tab, with the identity filter; each product page shows every task with
  that product identity (its plans' tasks and its unattached tasks).
- Later, optional: "Claude, add to the tasks …" — Claude writes to Firestore with a limited credential (only the
  `sync` collection), or appends to a `bank-inbox.json` that a **Sync** button imports (ids make a double import harmless).

## Part 2 — Goals made simpler

What stays: short-term goals, long-term goals, progress bars, current goals shown in the main planner.
What goes: sessions linked to goals for progress, the lines between goals, the unlock mechanism.

### 2a. A short-term goal = its steps
- `steps: [{ id, text, done }]`. Progress = steps done / all steps. No steps: a single done / not done tick.
- Sessions no longer count toward goal progress (old `goalId` on old sessions stays in the data, unused).
- Goal page: add, rename, reorder, tick and delete steps; the bar updates at once.

### 2b. A long-term goal = a group of short-term goals
- Only a container; its bar comes from its short-term goals. A short-term goal is in at most one long-term goal.
- Long-term goals are not placed in stages. They show as icons with their bars **at the top of the goal page**.

### 2c. Stages instead of the goal tree
- `stages: [{ id, title }]` in order; a short-term goal has `stageId` (none = in the **goal bank**).
  One **current** stage (e.g. `daySettings.currentStage`).
- Goal page: long-term icons + bars on top; the stages in order; then the goal bank.
- Drag short-term goals between stages and the goal bank. **Create next stage** after the last stage.
  In a stage: **Add from goal bank** and add a new goal.
- The main planner shows the **current** stage's goals. Mark a stage done / make the next one current by hand.
- Remove the tree lines and the unlock mechanism (code and UI).

### 2d. Moving the existing goals (one time, after the backup, shown before it writes)
- Short-term goals start with no steps (offer to turn an old `targetCount` into N empty steps — ask).
  Goals already complete stay done.
- Goals marked `current` → a first stage "Now", made current. Other short-term goals → goal bank.
- Long-term goals keep their short-term goals through `parentIds`.

## Part 3 — Sessions become live, timed work; the calendar only has events and deadlines

### What goes
- Saved sessions (templates) and the day format system: removed from the app (data kept, unused).
- Sessions as blocks on the calendar: gone. Old dated sessions stay in the records; show them read-only in history.

### Calendar
- Shows only **events** (appointments at a set time) and **deadlines** (a deadline item, and any bank task or
  goal with a due date). Nothing else.

### Start session
1. A **Start session** button (main planner, and easy to reach on the phone).
2. Before starting: pick the **session kind** (Business, Personal / errands, Workout, Study; the list is editable).
3. **Start** starts a clock. **Pause** / **Resume**; **End** saves the session.
4. While it runs, the screen shows what this kind of session is for, and everything can be ticked off as you go:
   - **Business**: all business tasks from the task bank, by plan → stage and unattached by identity, with the
     identity filter.
   - **Personal**: all personal tasks.
   - Ticked tasks stay visible, crossed out, until the session ends; then they leave the bank lists and go to a
     **Done** view (kept, never deleted).
   - **Workout**: pick a workout (e.g. Leg day); it shows that workout's exercises (sets / reps) to tick off.
     Workouts are a small editable list `{ id, name, exercises: [{ name, sets, reps, note }] }`.
   - **Study**: by default the study goals of the **current stage**, with their steps and bars, the stage view
     and the long-term bars; tick steps as you go. A **Pick another goal** button lets you choose any goal instead.
5. Ending saves a **session log** entry: `{ id, date, kind, workoutId?, startedAt, endedAt, activeMs (without
   pauses), ticked: [what was ticked in it] }`, in the month record like dated items now.
6. A session survives closing the app / switching device: the running state (start time, pauses) is saved, so the
   clock is right when the app opens again.

### Day progression
- A **Day progression** button: for the day, each session (kind, time spent without pauses), total time per kind,
  what was ticked, and goal progress that changed. (Skill progress: see "Skills" below.)

## Decisions (owner, 2026-12-20)
1. **Skills**: leave them as they are for now — don't rework skill XP in this plan. They will later be merged with
   ETI's "bubble up" system (a separate plan). Keep whatever skill XP needs working; if removing linked sessions
   would break it, keep the minimum to leave skills unchanged and say so.
2. **Long-term goal bar** = the average of its short-term goals' bars.
3. **Goal bank and task bank stay separate.**
4. **Identity** (see the word list and Part 1): products only for now, more identity types later; one filter in the
   task manager, the Planner's bank and the session screen.
5. **Study session**: current stage's goals by default; a **Pick another goal** button to choose any goal.
6. **Ticked tasks**: crossed out until the session ends, then into a **Done** view; never deleted.

## Order of work
1. Part 0 (read + back up).
2. Shared data layer, in Coath/shared, with tests, ETI's copy made to match: bank (new shape), identities,
   steps / stages / `stageId`, workouts, session log, deadlines. They change the same files, so together.
3. Part 2 goal page (stages, drag, long-term icons) and removal of lines / unlocks; then 2d (move old goals).
4. Part 1 screens: Task bank in the Planner, bank tab in the task manager, product pages.
5. Part 3: calendar to events + deadlines only, remove saved sessions / day formats, Start session, Day progression.
6. Optional: Claude capture.

After each step: run the tests, try it on the phone, commit.
