# State

How a sphere stays consistent: what state it's in, what each operation does to that state, why windows end and the thread survives them, and how several foci and devices share one sphere. What a focus node is, and how it's opened, attached and closed, is in [focus](focus.md).

_Status tags: **proven** (exercised in real daily use) · **advanced** (opt-in, proven but with sharp edges) · **unexercised** (designed, not yet used in practice). This chapter holds the architecture: what's guaranteed, how the parts fit and why. The mechanics live in the frames it links to._

---

## The idea

A sphere is a **state machine.** At any moment its files are in one consistent state, and every operation is a defined move between states. Git is the substrate underneath: it makes each move durable, reviewable and reversible. — **proven**

| State | Means |
|---|---|
| **Bootstrap** | The sphere is being created. Its structure doesn't exist yet |
| **Working** | Changes in progress, not yet saved |
| **Grounded** | A clean state, saved. Safe to stop and pick up cold later. Every grounded state is a commit |

**The human lives in real time; the sphere lives on its last grounded state.** Anything not grounded is, to the sphere, not yet true. This is deliberate: it gives the human a clear moment of review before work becomes the sphere's memory.

**Two levels,** with several [focus nodes](focus.md) open — _unexercised_: the sphere is always grounded (its state is its latest commit on `main`, never the working folder), and each focus moves between working and grounded. With one focus open, the two are the same thing, which is how a sphere has run in daily use. The stance, in full: the [continuity](../common/core/protocol/lenses/continuity.md) lens.

## Why windows end, and why that's fine — **proven**

An AI's working context is finite, and degrades as it fills. The cure is to **close a window at a natural stopping point and attach a fresh one**; what stops people is the fear of losing what the old window knew. **The sphere is the answer to that fear.** The better it captures context at ground, the less there is to lose by closing. *How much you hesitate to close a window is a measure of how well your sphere captures.* What carries the thread is the [focus node](focus.md) the window was attached to, which also gives compartments (one clean container per pursuit), delegation (a fresh context for one job) and parallelism.

## The parts

| Part | Status | Mechanics |
|---|---|---|
| **The operations:** `ground`, `peek`, `undo`, `revert`, and the composites `attach`, `detach`, `close` | **proven** | [state-machine](../common/core/protocol/frames/continuity/state-machine.md#the-operations) |
| **Ground, step by step:** update the work, write the focus, apply confirmed changes, rebuild, reconcile, commit under a lock, report | **proven** | [state-machine](../common/core/protocol/frames/continuity/state-machine.md#ground-step-by-step) |
| **Aiming undo and revert** by node, and by kind of file | _unexercised_ | [state-machine](../common/core/protocol/frames/continuity/state-machine.md#aiming-undo-and-revert) |
| **Checking before acting on shared state,** shapes that avoid conflicts, unexpected changes | **proven** | [check-shared-state](../common/core/protocol/frames/continuity/check-shared-state.md) |
| **Without git:** a documented fallback, one focus in the foreground at a time | _unexercised_ | [without-git](../common/core/protocol/frames/continuity/without-git.md) |
| **Focus verbs** (open, attach, detach, close) | **proven** | [focus](focus.md) |

## Guarantees

1. **Ground is the one way state reaches the sphere.** There's no separate sync: with several devices, ground pulls before committing and pushes after. Merging a child into its parent isn't a step either; a child reports up in its own ground.
2. **Nothing commits sphere state without approval:** the human asking to ground, or a **standing approval** they set up (a scheduled end-of-day ground, an agent told to ground its own work). Nothing else.
3. **Every commit is a sane state.** A ground commits one node's held files, its appends and its confirmed reference changes; holds are exclusive, so nothing in it depends on another node's unfinished work. Generated files are rebuilt from what's committed, never from the working folder. — _unexercised_
4. **Stage only what the focus holds,** never everything in the folder: other changes may belong to another focus or to the human. Ground holds a short lock while it commits, so two foci take turns. — **proven** (staging) · lock _unexercised_
5. **Composite operations declare their parts.** A composite's contract is the union of its parts', and if a part fails it stops and says which. Read-only operations write nothing.
6. **Undo and revert never destroy.** They add a commit that reverses an earlier one, so trying something is cheap. — **proven** **Every commit names its node,** so a revert can be aimed: undo in a focus reverses only that focus's last ground; reverting the whole sphere reaches into every focus, so each grounds or detaches first and the human confirms. Each [kind of file](nodes.md#guarantees) is reversed the way it's written: appended history is never removed (a revert appends why), and a change to what the sphere believes is named before the human says yes.
7. **An unexpected state stops and asks.** An operation that finds changes it didn't make shows them and asks: save, set aside, or abort. "Clean" is scoped to the node; what stops it is a change no open focus holds. **A failing commit check is never bypassed:** the cause is fixed, or the human names a recorded exception for that check alone.
8. **The words are the human's.** The operation names are the spec's; a build sets what the human says and hears (*ground* and *"Grounded: 3 files · a1b2c3d"*, or *save* and *"Saved."*), and the human can add their own. Only confirmed words trigger a ground; an ambiguous phrase gets a question.
9. **A good ground is measured by a cold attach:** a fresh window, with no memory of the last, should be able to continue. — **proven**
10. **One sphere repo, separate from code repos.** Grounding the sphere never commits to the project being worked on. — **proven**
11. **Commit subjects are part of the contract,** because undo and revert find a focus's commits by them (`ground [f21-plumbing-quotes] — summary`, `undo [f21-…] — …` with a `Reverses:` line, `revert [f0-main] — sphere back to <commit>`). A focus's undo history starts at its `opened` commit, so a reused number never reaches an older focus's commits.
12. **A sphere never silently stops backing up.** A remote with no upstream isn't pushed to, and every ground says so in its one-line report.
13. **Content conflicts are never resolved silently.** Generated views are rebuilt from the merged sources; views kept by hand are resolved like content; the human's own files get a proposed resolution they confirm, in plain words for a non-technical human. History files merge by union, so two devices appending to one history keep both sides. — _unexercised_
14. **Ground commits the source; views follow.** Human-facing views are committed so people can read them; machine-only caches never are. Surface views are refreshed from the source, never committed as a second coupled change (see [registries](registries.md)).
15. **Without git, a sphere is supported only as a fallback.** One focus in the foreground at a time, a lock file at attach, no undo or revert. *Why:* without history, two writers, a cloud sync, a crash halfway through a ground, or an edit while a window is attached have no safety net. — _unexercised_

## Sharing one sphere

- **Same machine:** several windows share one working folder; ground stages only what each focus touched, under the lock.
- **Several devices:** each has its own copy of `main`; ground pulls and pushes.
- **Shapes that avoid conflicts:** one file per item takes most writes; a shared table every focus appends to conflicts often, so the sphere prefers the first when it designs a record. Shared files that remain are written only at ground, after re-reading.
- **A cloud-synced folder works, with a warning.** A sync service can damage a repository by rewriting `.git/` under git. Builds don't move git data out of the folder. _Planned:_ the startup check notices a known sync folder and says so once. One sphere has run this way for months with no damage.

## How it fits

- **[Focus](focus.md):** every operation acts on one focus node; the focus is the thread across windows.
- **[Nodes](nodes.md):** the four kinds of file decide how each is written, and how each is reversed.
- **[Knowledge](knowledge.md), [guardrails](guardrails.md):** new facts and rules are proposed at ground, not written.
- **[Rhythm](rhythm.md):** the wrap is a ground; a scheduled wrap is a standing approval.
- **[Loading](loading.md):** ground is what lets a long window end.
