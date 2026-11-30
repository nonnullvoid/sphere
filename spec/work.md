# Work

_The work model for 1.0. A more flexible work model can replace it later, behind the [same interface](#the-interface)._

How a sphere tracks what its human is doing: what a piece of work is, how work grows from a single thing into a tree, how plans give it direction, and how its real progress stays honest.

_Status tags: **proven** (exercised in real daily use) · **advanced** (opt-in, proven but with sharp edges) · **unexercised** (designed, not yet used in practice). This chapter holds the architecture: what's guaranteed, how the parts fit and why. The mechanics live in the frames it links to._

---

## The idea

Work is anything the human is trying to change in the world: a job hunt, a kitchen renovation, a health goal, a codebase. It's usually the part of a sphere that changes most, and the part a human would miss first. Three ideas shape it:

1. **One kind of thing, recursive.** Every piece of work is a **work node**, and any node can hold others. A node can be a task to its parent and a project in its own right; labels (area, project, task) are a light judgment, never a structural rule. — **proven**
2. **Plans give direction.** A plan says where the work is going and why this path, so what's next comes from the plan, not a fresh judgment in every window. Plans live beside the work, not inside it. — _unexercised_
3. **Plan is asserted; progress is measured.** Progress is read from evidence, never from checkboxes, and **the gap between the two is the most useful signal the work layer produces.** — **proven**

The stance, in full: the [work-tracking](../common/core/protocol/lenses/work-tracking.md) lens.

## The parts

| Part | Status | Mechanics |
|---|---|---|
| **The work node:** `work.md` (current state: frontmatter for one line, then Now, Context, References, Checklist, Notes) and `progress.md` (history); labels, names, templates | **proven** | [work-breakdown](../common/core/protocol/frames/work-tracking/work-breakdown.md) |
| **States** (planned, active, paused, done, dropped, and ongoing), **progress from evidence,** stalls, true at the edges | **proven** | [work-progress](../common/core/protocol/frames/work-tracking/work-progress.md) |
| **The index and tree view,** what's in focus, *what's on my plate*, archiving | _unexercised_ | [work-registry](../common/core/protocol/frames/work-tracking/work-registry.md) |
| **Plans:** direction, phases and steps, assumptions, versions, following and finishing | _unexercised_ | [plans](../common/core/protocol/frames/work-tracking/plans.md) |
| **Ideas,** one file each, refined until they graduate or are parked | **proven** | [idea-nodes](../common/core/protocol/frames/idea-capture/idea-nodes.md) |
| **Witness:** the growth ledger and themes | **proven** (optional) | [growth-ledger](../common/core/protocol/frames/growth-tracking/growth-ledger.md), [growth-themes](../common/core/protocol/frames/growth-tracking/growth-themes.md) |

```
layers/work/
├── <node>/              work.md + progress.md, and anything else it needs (linked from References)
├── archived/<node>/     finished work, moved out of the way
├── plans/<plan>/        plan.md + history.md; archived/ for done or dropped plans
├── templates/           starting shapes for kinds of work
└── index.md             generated: the work tree and its quick info
```

## Guarantees

1. **True at the edges.** — **proven** When a window attaches and when it grounds, the work it touched is true: each touched node gets a progress entry, a refreshed summary, state and Now, and progress re-measured. In between, the sphere may update work as changes are mentioned, but doesn't promise to. *Why:* boundaries can be checked; ambience can't.
2. **The tree lives in `parent:`, never in folders.** Folders are flat; moving work is a one-line edit. **Depth is a dial:** a flat list is a tree one level deep, a checklist line is promoted to a node when it needs its own memory, and nothing migrates as work grows. — **proven**
3. **No grouping above the tree.** Top-level work isn't grouped into life, work or home: names already say where things belong, and a fixed grouping goes rigid as soon as one thing belongs in two places (is an immigration case career or life?). Whether a sphere misses groups is left to real use to show.
4. **Labels and words are display.** `kind:` is optional and inferred when absent; a build can rename the labels for its audience (workstream, project, task); the structure underneath never changes.
5. **Paused always says on what,** in `waiting_on:`. *Why:* paused work without a reason quietly becomes forgotten work. **Ongoing work doesn't finish;** marking it done is asked about. **Archived is where a node is, not a state.**
6. **Focus is a separate axis from state, and it's computed.** A work node is in focus when an open [focus node](focus.md) holds it; nothing about focus is stored on the work, and there's no separate pin. The sphere may suggest a focus, ranked by what the human just said, what's waiting on them, what was recently touched and what's coming due, but a suggestion is never written into a node.
7. **Progress is measured from evidence:** children finished, plan steps completed, things that actually shipped. **Stalls are visible:** an active node with no real movement is flagged, not hidden.
8. **Plans live beside the work,** and are always optional. A plan can guide any nodes; which ones is computed from each node's `plan:` link, which names the plan and its major version. **A minor refinement needs no approval** and is announced in a line; **a change of direction is a proposal until the human approves it,** then every node following the plan is reviewed. A plan's assumptions can point at knowledge, so a plan that has outlived its premises is flagged. A deviation from the plan is recorded with its reason and raised at ground.
9. **Work keeps its shape.** When the AI drafts a plan, it becomes a plan and nodes in the model, **never a free-floating document of its own invention.** *Why:* ad-hoc structure is painful to clean up later.
10. **Finishing looks both ways.** Children still in progress block an archive until each is finished, moved, or dropped with why; a focus still holding the work is named first ([finishing a node](nodes.md#guarantees)).
11. **The index is generated from frontmatter alone,** so it stays fast with hundreds of nodes.

## Ideas come before work — **proven**

**An idea is not work until it graduates.** A work tree full of maybes stops saying what the human is actually doing, so ideas live apart, one file each, in `layers/ideas/`.

- **Capture has no friction:** the file is written the moment the human names an idea, with no review (the deliberate opposite of [knowledge](knowledge.md#the-parts), where every fact is proposed). **The capture is kept verbatim, with the conversation around it,** because an idea out of context is unreadable a month later.
- **Ideas are refined like a lens:** the AI proposes a clearer shape, the human decides. When one is ready to act on is the human's call.
- **Collections are computed** from each idea's `topics:`, never kept. The `sphere` topic is [evolution](evolution.md#the-parts)'s list.
- **Every idea graduates or is parked,** with an outcome, and moves to `archived/`, findable by name. Open ideas surface at the [anchors](rhythm.md#the-parts), so they don't rot unseen.

## Witness (optional)

Finished work is also evidence of growth. A build can add a **witness** layer that records it and shows it back. **The sphere is the unit that grows:** humans and AIs do its work together, so by default it shows the sphere's growth; a sphere can track the human and the sphere apart, the human only, or the world it tends. **It's motivation, not a scoreboard.** — **proven**

- **Quiet by default, loud on milestones.** **Honest, auditable scoring:** every point traces to something that happened. Several lanes, so something moves even in a quiet week.
- **The ledger is the fixed point.** A plain, non-thematic record of what got done, with evidence, kept once. **A theme isn't a skin:** it owns the whole growth model (currency, progression, look), and swapping it swaps all of that while the ledger survives and can be replayed. Exports read the ledger, never the theme.
- **Growth, work and position are separate,** each with its own owner. A model that tries to be all three goes stale on all three.

## Advanced: mirrors — **advanced**

A **mirror** keeps a node's status in step with an outside tool, such as a team's tracker. It's **one-way by default** (the sphere pushes a summary out and never takes its truth from the tool), everything it sends passes the [outbound guard](../common/core/protocol/frames/human-is-highest/outbound-guard.md), and only what it's told to send leaves.

## The interface

What any replacement for this work model has to honor, so projections, focus nodes, plans and other spheres keep working (see [registries](registries.md#guarantees)):

- Each node has a stable, unique name, a `title`, an optional `kind`, a `parent`, a `state` and a one-line `summary`.
- A generated index lists every node with those fields.
- Each node keeps a history that focus nodes append to at ground.
- Nodes can name the plan and major version they follow.

## How it fits

- **[Focus](focus.md):** a focus holds the work it's for; holds grow from what it touches.
- **[Knowledge](knowledge.md):** a fact's *current → intended* gap is often where work comes from; finished work is asked what should outlive it.
- **[Nodes](nodes.md):** work, plans and ideas are all the one shape.
- **[Projections](projections.md):** the work dashboard and witness views read the index and the ledger.
- **[Rhythm](rhythm.md):** the anchors surface stalled work, open ideas and wins.

## Senses and commands — _unexercised_

**Senses:** `work-stalled`, `plan-deviation`, `node-archived` for work and plans, `stale-found` for the index or a plan's assumption, and `milestone-reached` where a build has witness. Adding, moving and state changes are records in each node's progress, not senses.

**Commands** (natural phrasing works too): *"add [task or project] under [parent]"*, *"move [node] under [parent]"*, *"pause [node]"*, *"drop [node]"*, *"done"*, *"archive [node]"*, *"what's on my plate?"*, *"show the tree"*, *"plan [node]"*, *"replan [plan]"*.
