# Coath Planner: task bank + simpler goals

A plan to run with Claude Code on the PC, inside the **Coath** project (the Planner app, the task manager and
the shared planner code live there, not in ETI). Written 2026-12-20 from a phone session that could not see Coath.

How to use it: open Claude Code in the Coath folder and say
"Read ETI/docs/plans/2026-12-20-coath-bank-and-goals.md and do it stage by stage. Show me the plan for each stage before you change code."

Words used in this plan, so the two kinds of "stage" don't get mixed up:
- **Step**: a small item inside one short-term goal, ticked off when done (the goal's progress bar).
- **Stage**: a phase of the roadmap; holds short-term goals. One stage is the current one.
- **Long-term goal**: a group of short-term goals. Nothing else.
- **Task bank**: loose tasks/ideas, by product, waiting to be scheduled as sessions.
- **Goal bank**: short-term goals that are not in any stage yet.

---

## Part 0 — Before anything: read and back up

1. Read the current goal code: the shared `planner-logic.js` / `planner-data.js` (Coath/shared), the Planner
   app's goal page (the goal tree, its lines, the unlock mechanism), the side panel's goal rings, and the task
   manager / product pages. Write a short list of every place that reads `goalId` on sessions, `parentIds`,
   `targetCount`, `components`, `current`, `business`, unlocks or tree lines.
2. Take a backup of the Firestore planner records (`sync/planner` and every `sync/planner_YYYY-MM`) to a dated
   JSON file before any change to the data. Nothing in this plan deletes old fields from the data; old fields are
   only no longer used.

## Part 1 — Task bank (data layer already written)

The data-layer part is done and tested, but in ETI's copy of the shared files, on ETI's branch
`claude/peaceful-sagan-jkomyy` (commit "Planner: task bank data layer"):
- `Files/planner-shared/planner-data.js`: a `bank` list in `sync/planner` (`bank.<id>`), and `scheduleBank(bankId, session)`
  which turns a bank item into a dated session and removes it from the bank in one write.
- `Files/planner-shared/planner-logic.js`: `bankItem()`, `bankByProduct()`, `bankFor()`, `sessionFromBankItem()`.
- `Files/planner-shared/test/bank.test.mjs`: tests with an in-memory Firestore.

To do:
1. Apply the same change to Coath/shared (the original), then make ETI's copy match it again (Coath's test that
   compares the copies must pass). Move the test into Coath's test setup.
2. Decide what "product" is. Today a bank item's product is a goal id (`goalId`). With Part 2, a product should be its
   own short list ("products": ETI, Coath, …) rather than a goal. Recommended: add a `products` list
   `{ id, name, color }` and give bank items `productId` instead of `goalId`; check whether the existing `kinds`
   list already is this.
3. Planner app: a **Task bank** screen — quick add (title + product), grouped by product, edit / delete,
   **Schedule** (pick a day, optional length → `scheduleBank`). Works on the phone.
4. Coath task manager: a Bank tab with the same groups; each product page shows that product's bank items.
5. Later, optional: "Claude, add to the tasks …". Either Claude writes to Firestore with a limited credential
   (only the `sync` collection), or appends to a `bank-inbox.json` file that a **Sync** button imports
   (each item has an id, so importing twice adds nothing). Not needed for the rest.

## Part 2 — Goals made simpler

What stays: short-term goals, long-term goals, progress bars, current goals shown in the main planner.
What goes: sessions linked to goals for progress, the lines between goals, the unlock mechanism.

### 2a. A short-term goal = its steps
- A short-term goal gets `steps: [{ id, text, done }]`. Progress = steps done / all steps.
  No steps: the goal is a single tick (done / not done).
- Sessions no longer count toward goal progress. Remove the "link this session to a goal" step from making a
  session (keep the old `goalId` on old sessions in the data; just stop using it for progress).
- Goal page: add, rename, reorder, tick and delete steps; the bar updates at once.

### 2b. A long-term goal = a group of short-term goals
- A long-term goal is only a container: it lists its short-term goals; its bar = how many of them are done
  (or the mean of their bars — pick one and show it the same everywhere).
- A short-term goal belongs to at most one long-term goal (use the existing `parentIds`, first entry; or a
  single `longId` — pick the simpler one after Part 0).
- Long-term goals are **not** placed in stages. They show as icons with their bars **at the top of the goal page**.

### 2c. Stages instead of the goal tree
- New list `stages: [{ id, title }]` with an order; a short-term goal has `stageId` (or none = it is in the
  **goal bank**). One stage is the **current** stage (e.g. `daySettings.currentStage`).
- Goal page layout: long-term goal icons + bars on top; then the stages as columns/sections in order; then the goal bank.
- Drag a short-term goal between stages, or between a stage and the goal bank.
- **Create next stage** button after the last stage. Inside a stage: **Add from goal bank**, and add a new goal.
- The main planner (and the side panel's rings) show the goals of the **current** stage, like the current goals now.
- Mark a stage done / make the next one current (no automatic unlocking).
- Remove the tree lines and the unlock mechanism (code and UI). Old unlock data stays in the records, unused.

### 2d. Moving the existing goals
A one-time step, run after the backup, shown to the owner before it writes:
- Short-term goals: no steps yet (old `targetCount` is ignored; if it is useful, offer to turn it into N empty
  steps — ask). Goals already complete stay done.
- Goals marked `current` → put into a first stage "Now", made the current stage. Other short-term goals → goal bank.
- Long-term goals keep their short-term goals through `parentIds`.

### Open questions for the owner (ask before Part 2)
1. **Skills**: skill goals get XP from done sessions linked to them. Keep that (skills are the one place
   sessions still link), or turn skills into normal goals with steps?
2. Long-term bar: count of finished short-term goals, or the mean of their bars?
3. Is the goal bank the same thing as the task bank, or separate? (This plan keeps them separate:
   tasks become sessions, goals go into stages.)
4. Product = a new `products` list, or the existing `kinds`?

## Order of work
1. Part 0 (read + backup).
2. Part 1 steps 1–2 (shared data layer in Coath + ETI copy match), together with the data part of 2a–2c
   (`steps`, `stages`, `stageId`, progress functions), since they change the same shared files. Tests for each.
3. Part 2 goal page (stages, drag, long-term icons) and removal of lines / unlocks.
4. Part 2d move of the existing goals.
5. Part 1 screens: Task bank in the Planner, Bank tab in the task manager, product pages.
6. Optional: Claude capture.

After each step: run the tests, try it on the phone, commit.
