# Focus

What the human is focusing on with the model, and how that focus is held, worked, narrowed and closed. Sessions and agents are two ways of working on a focus node.

_Status tags: **proven** (exercised in real daily use) · **advanced** (opt-in, proven but with sharp edges) · **unexercised** (designed, not yet used in practice). A focus tree one level deep, one focus per thread of work side by side, has run daily in one sphere, so those parts carry **proven**; the deeper tree, holds and carving are **unexercised**. This chapter holds the architecture: what's guaranteed, how the parts fit and why. The mechanics live in the frames it links to._

---

## The idea

A sphere is made of trees of the same unit, a [node](nodes.md). Understanding asks how the human thinks, knowledge how things are, work what's changing. **Focus asks what the human is focusing on, with the model,** and answers a question every sphere needs answered: *what's in focus right now?* It's the focus node a window or run is attached to, and what that node holds.

**A focus node is an intention plus the memory of pursuing it.** That's exactly what a good ground writes down, and exactly what survives a window closing. The node doesn't keep context (built at each attach, lost when the window closes) or ability (borrowed from the protocol through its loadout). Focus is co-created: the sphere has no focus of its own apart from the human's. Moving down the tree narrows it: from the root, [main](#main-the-root-focus) (the sphere itself), to the kitchen renovation, to getting three plumbing quotes.

**Focus is not work.** Work is what's changing in the world; focus is what's being attended to. **Work is the line; focus nodes are the dots** along it, each picking some of it up and putting it down. A focus can hold several pieces of work, only knowledge, or the sphere itself.

**A window is not the focus,** the way a terminal session over a remote connection isn't the machine: windows attach and detach, and a degraded one can be closed and a fresh one attached with nothing lost. That's also why a sphere is **independent of any one AI tool.** — **proven** **A session and an agent aren't two kinds of thing,** but two ways of working a focus node, told apart by who chooses each step: the human, turn by turn (a session, in *together* [collaboration mode](modes.md#the-parts)), or the model, checked at gates or afterwards (an agent, *supervised* or *unattended*). The stance, in full: the [focus](../common/core/protocol/lenses/focus.md) lens.

## The parts

| Part | Status | Mechanics |
|---|---|---|
| **The focus node:** `focus.md` (intention, holds, modes, Now) and `history.md` (Did, Decided, Next, Pointers); a number and a name; the verbs; main | **proven** | [focus-nodes](../common/core/protocol/frames/focus/focus-nodes.md) |
| **Foreground, background and stale;** listing what's in focus; reconciling | **proven** (one level) | [focus-nodes](../common/core/protocol/frames/focus/focus-nodes.md#foreground-background-and-stale) |
| **Holds:** the nodes a focus pursues; soft claims; writing by kind of file | _unexercised_ | [focus-holds](../common/core/protocol/frames/focus/focus-holds.md) |
| **The tree:** opening a child (carving the hold), talking across an edge, reporting up, closing, agents | _unexercised_ | [focus-tree](../common/core/protocol/frames/focus/focus-tree.md) |
| **The state contracts** behind the verbs | **proven** | [state](state.md) |

| Verb | Does | Commits? |
|---|---|---|
| **open focus** | starts a focus, or a child if you're inside one | yes (a ground of the parent) |
| **attach** | brings a focus to the foreground and runs the whole briefing (*resume*, *continue*, *pick up*) | no |
| **ground** · **detach** · **close focus** | saves; saves and sends to the background; saves, writes the last entry and ends it | yes |
| **peek** | what's changed and unsaved, by focus | no |
| **undo** / **revert** | reverses this focus's last ground, or goes back further | yes, as a new commit |

## Guarantees

1. **Memory belongs to the focus, not to the agent or the window.** It's the node's history, in files the human can read; anything that attaches gets the same memory. A delegated agent is a child focus: a fresh context, its `focus.md` as the task, one report back that lands in the sphere, not only in the parent's context.
2. **Attaching runs the whole briefing,** never a lighter find-and-skip. — **proven** *Why:* a window that knows the plan but not the story redoes or contradicts what the last one settled. An ambiguous reference shows candidates; it never guesses.
3. **Focus talk is a command, not prose.** — **proven** *"Open a focus for the kitchen"* opens one. *Why:* missing it once meant several turns of work done outside any record. Every change to a focus reports back in one line, so a miss shows on the next turn.
4. **Drift decides, and the human confirms:** an intention shifted a little is a rename; drifted out with the old one unfinished is a child; drifted out with the old one finished is a close and a new focus. Closing stops being a matter of feel.
5. **Only closing ends a focus.** Foreground (a window or run attached) and background (held, nothing attached) are both open. **Stale is how serious unsaved work is, not how long it's been quiet:** stale with unsaved work is offered for recovery, never discarded.
6. **Each fact has one home.** **Facts** (the node exists, when it grounded, what it touched) are computed from git; **meaning** (intention, holds, status, modes) lives in `focus.md`; **runtime** (foreground or background, which window) lives in `surface/state/focus/`, never committed. *Why:* a fact stored in two places drifts; this shrinks what can drift to a few cases, each surfacing as a question. — **proven**
7. **A number carries identity; a name is memorable.** `f21-plumbing-quotes`: the number never changes, the name can (old names kept in `aka:`). Commits start `[f21-`, so a node's whole history is found by its number. Main is always `f0`.
8. **`holds:` names nodes, never files,** and the most specific hold wins. **Git can't tell which window changed a file,** so a ground goes by holds, never guesses: it commits what the focus holds, lists anything else no focus holds (left for main), and asks *"hold it too?"* only about files its own window edited.
9. **Write only to what you hold.** A hold is exclusive, so **opening a child carves part of the parent's hold out** and gives it back when the child closes. Reference (facts, lenses) is never written directly: confirmed changes are applied one at a time at ground, so two foci proposing about one topic never touch the same file, and two proposals about one fact are a real disagreement put to the human. **Claims are soft:** overlap is caught when it's claimed, through the parent, and the human can always say "both". Reading is never claimed.
10. **Nodes talk through their parent, never sideways.** — **proven** *Why:* direct messaging between siblings was tried, and they started taking over each other's work. Across an edge there are three verbs: inspect, request (never command), share (offer, never overwrite). A child reports up with one line at the top of the parent's history; **what's waiting is computed** from those lines, so nothing is marked read.
11. **Closing settles what a focus held,** asked once (give it back to the parent, by default, or release it), written in the child's last ground so undo reverses the whole close. Open children are asked about once: close them too (deepest first), move them up, or keep this open. A child with a window attached is never closed under it.
12. **One branch.** Every focus commits to `main`. **Holds, not branches, keep foci apart.** *Why:* a branch per line of work was tried in daily use, and most of its sharp edges came from the branches themselves (silent fallback, detached checkouts, startup files conflicting on merge), not from parallel work. Ground is already the review; revert by node is already the throwaway. — **proven** (one branch, a tree one level deep) · deeper tree _unexercised_
13. **Outside branches stay outside.** A code repo's branches and pull requests belong to the code; a focus only points at them (`points-at:`). — **proven**
14. **An unattended run grounds only under a standing approval,** scoped to what it holds; its reference proposals still wait for the human.
15. **Each question is asked where it belongs.** A ground asks only about its own focus. Stale unsaved work elsewhere is the one sphere-wide item that interrupts, in a line when a window starts, because it's the one case where waiting can lose work. Long-quiet foci are raised when listing what's in focus; an answer sticks.

## Main, the root focus

**`f0-main` is always open, never closed, and where any window is until it attaches to something else.** — _unexercised_ It's the sphere itself, as a focus. A window that only reads leaves nothing behind; one that writes grounds into main without opening a node. Main holds nothing (it covers whatever no open focus holds), quick windows only append to its history, and it has no heartbeat. **Real work gets offered a focus once:** a window grounding into main a second time is probably not quick. *Why a root rather than "no focus":* an unattached window that grounds would otherwise have nowhere to put its record.

## Where overlap really happens

One sphere ran parallel lines of work, each on its own git branch, daily for six months. About **1 in 6 merges** had two lines writing the same file; about **1 in 20** conflicted; most of it was one pattern, a shared task list written by a parent and its children at once. The registry of open work, one file per line of work, never conflicted. That's two writers on one current-state file, a question of which way writes flow, not of branching: carving the hold removes it, and history appends never contend. _Expectation, not yet measured in this design._

## The tooling contract — _unexercised_

- **Heartbeats** live in `surface/state/focus/<number>.json` (`last_seen`, the window's client label), updated by any sphere command. The window says which focus it's in (the reference tooling reads `SPHERE_FOCUS`). **A node counts as foreground while `last_seen` is within 30 minutes.** Heartbeats are per device and never committed, so a focus in the foreground on another device looks background here.
- **Commits name their node** (`ground [f21-plumbing-quotes] — summary`), and a reversal names what it reverses in a `Reverses:` line (see [state](state.md#guarantees)).
- **When children close with their parent,** the AI writes each child's real last entry; the tooling only adds a plain `closed with f20` entry where none was written.
- **History merges by union** across devices, and entries are never re-sorted. A node in the foreground on two devices is the one case where a device merge can still conflict.
- **Without git,** only one focus can be in the foreground at a time (see [state](state.md#guarantees)).

## How it fits

- **[State](state.md):** every verb is a state transition with a contract; ground is the one way a focus reaches the sphere.
- **[Work](work.md#guarantees):** a work node is in focus when an open focus holds it; focus is computed, never stored on the work.
- **[Modes](modes.md):** a focus carries its operating mode, collaboration mode and persona: *who* the AI is, *what* is pursued, *who* chooses each step.
- **[Agent trust](agent-trust.md):** an agent's definition and trust live there; each run is a window on a focus node.
- **[Rhythm](rhythm.md):** a day or a week can be a long-lived background focus; what's waiting surfaces at the anchors.
- **[Replication](replication.md):** a focus and its children can be exported together, as one pursuit.

## Design notes

1. **Whether the rules remove overlap in use** is still to be seen: the merge history shows where the sharp edge is, not how common it is.
2. **Changes that only make sense whole get no branch,** not even opt-in. For a large restructure, checkpoint first and revert by node if it goes wrong.
3. **Offered changes wait in the sender's own history.** If that gets hard to follow, a single `offers.md` of what's unsettled is the next step; not before.
