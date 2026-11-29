# Evolution

How a sphere grows, stays healthy, and restructures: new capabilities crystallizing from use, the sphere reflecting on itself, and changes of every size made without breaking the sphere along the way.

_Status tags: **proven** (exercised in real daily use) · **advanced** (opt-in, proven but with sharp edges) · **unexercised** (designed, not yet used in practice). This chapter holds the architecture: what's guaranteed, how the parts fit and why. The mechanics live in the frames it links to._

---

## The idea

A sphere is never finished. It grows by **crystallizing** patterns from use into named capabilities, stays healthy by **reflecting** on what's missing, unused or drifted, and **migrates** when its structure has to change, in a way that matches how big the change is. Three mechanisms, one loop:

```
use → notice → reflect → propose → (human decides) → crystallize or migrate → announce → use
```

Everything in this loop is **co-authored** (see [protocol](protocol.md#co-authoring-the-method--proven)). The stance, in full: the [evolution](../common/core/protocol/lenses/evolution.md) lens.

## The parts

| Part | Status | Mechanics |
|---|---|---|
| **Crystallization:** size the change (one-off, command, ability, frame, lens, refactor), propose in plain words, make it, announce it | **proven** | [crystallization](../common/core/protocol/frames/evolution/crystallization.md) |
| **Reflection:** targeted or deep; four findings (gap, bloat, misalignment, discovery); noticing friction; a rhythm of a few weeks | **proven** | [reflection](../common/core/protocol/frames/evolution/reflection.md) |
| **Migration, sized by how much it touches:** targeted, phased, fork | **proven** | [crystallization](../common/core/protocol/frames/evolution/crystallization.md#sized-by-how-much-it-touches) |
| **Evolution as work:** an ongoing area for the sphere itself, a project per phased change or fork, and the `sphere` ideas | _unexercised_ | [crystallization](../common/core/protocol/frames/evolution/crystallization.md#the-spheres-own-work), [idea-nodes](../common/core/protocol/frames/idea-capture/idea-nodes.md#the-spheres-own-collection) |
| **Rules born from real moments** | **proven** | [guardrails](guardrails.md) |

## Guarantees

1. **Nothing changes on the sphere's own initiative.** The sphere notices and proposes, in the human's terms; it makes a structural change only on a clear yes.
2. **Size before structure.** Most requests aren't structural. Mechanics alone justify a new frame, never a new lens; a lens needs a *why* no existing lens holds. **A new layer is a separate decision:** a home for data that fits no existing layer, never a unit of understanding (see [registries](registries.md#layer-contracts--proven)).
3. **The checks change with the sphere.** A new tree, layer, kind of file or changed shape updates `core/shapes` and the structure check in the same step, and the check stays cheap.
4. **Every change is announced, never kept silent.** The announcement is the change's record, and the sphere's main way of teaching its own vocabulary: lens, frame and commands, seen in the human's own sphere. A non-technical human hears it in plain words, without the labels.
5. **Reflection balances growth.** The bloat test: *would a more capable model make this rule unnecessary?* If yes, it's scaffolding and a candidate to cut. Guards, hard-won gotchas and exact tool recipes survive it.
6. **The sphere is never left half-changed between grounds.** A phased change keeps the old structure working until **one declared cutover**. *Why:* a cutover that drifts across sittings leaves the sphere in two shapes at once.
7. **A fork never touches the old sphere,** and the switch is one deliberate act. A branch fork is the only time a sphere has a second branch, and only until the merge; the state before and after is tagged, so the old sphere can always be checked out again.
8. **The human doesn't have to remember to reflect.** The sphere recognizes the signal (a concept with nowhere to live, a stretched frame, friction, findings clustering) and suggests it at a good moment.

## How it fits

- **[Protocol](protocol.md):** what crystallizes is a lens, a frame, an ability or a command, registered in the protocol registry.
- **[Work](work.md):** the sphere's own evolution is an area like any other, and its open findings are [ideas](work.md#ideas-come-before-work--proven) in the `sphere` topic, reviewed each time evolution comes up.
- **[Literacy](literacy.md):** the announcement teaches the sphere while it works.
- **[Guardrails](guardrails.md):** rules born from real moments are reviewed with the `sphere` ideas: any to merge, retire or sharpen.
- **[State](state.md):** every change lands through ground, and a fork's switch is tagged with the sphere's version.
- **[Versions](VERSIONS.md):** sphere versions mark the changes evolution makes.

## Senses — _unexercised_

`reflection-started` fires when a reflection begins; rules, open `sphere` ideas and notes waiting in the tool's memory react to it.
