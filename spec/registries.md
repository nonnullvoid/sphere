# Registries

How a sphere knows what it contains without reading everything: small index files that are generated from the files they describe, so they can't quietly go out of date.

_Status tags: **proven** (exercised in real daily use) · **advanced** (opt-in, proven but with sharp edges) · **unexercised** (designed, not yet used in practice). This chapter holds the architecture: what's guaranteed, how the parts fit and why. The mechanics live in the frames it links to._

---

## The idea

A sphere grows to hundreds of files, so it keeps **registries**: short files listing what exists, what each thing is, and where to find it. The trap is that a list kept by hand drifts, and from then on the sphere reasons from a picture that's no longer true. So:

**Truth lives in one place.** A registry either points at that truth or is itself the only home for it. Never both. — **proven** The test for any file: if you could delete it and rebuild it from other files, it's a view; if you couldn't, it's truth, and nothing else should duplicate it.

Registries are one instance of a broader stance: **a sphere is a framework, not a one-off arrangement of files.** The stance, in full: the [sphere-framework](../common/core/protocol/lenses/sphere-framework.md) and [readable-substrate](../common/core/protocol/lenses/readable-substrate.md) lenses.

## The registry pattern — **proven**

Every registry is **an index** (what exists and where; the content lives elsewhere), with **an explicit contract** (if it isn't in the registry, the sphere treats it as not existing; nothing is found by scanning folders), that **declares the interface** its items satisfy, and that **is checked** by the tooling, however it's maintained.

| Registry | Lists | Maintained | Chapter |
|---|---|---|---|
| **Layers** (`core/layers.md`) | every layer: what it holds, depends on, may share | generated, from each layer's `contract.md` | below |
| **Surface** (`core/surface.md`) | every space in `surface/`: its kind, who can see it, whether it carries live state | generated | below |
| **Protocol** (`core/protocol/protocol.md`) | intents, abilities, commands, senses | AI-maintained, checked both ways | [protocol](protocol.md) |
| **Capability manifest** (`core/manifest.md`) | every lens and frame: its job, and when to load it | generated | [loading](loading.md#the-parts) |
| **Work index** (`layers/work/index.md`) | every work node as a tree | generated | [work](work.md) |
| **Knowledge index** | every domain and topic | generated | [knowledge](knowledge.md) |
| **Literacy index** | every tracked subject and library artifact, and what's stale | generated | [literacy](literacy.md) |
| **Ideas** (`layers/ideas/`) | every open idea; collections computed from `topics:` | authored, in each idea's file; the folder is the registry | [work](work.md#ideas-come-before-work--proven) |
| **Agents** (`core/ai/agents/index.md`) | every agent and its earned rung per kind of work | generated | [agent trust](agent-trust.md#the-parts) |
| **Projections** | every rendered view: source, freshness, home | generated | [projections](projections.md) |
| **Focus** (`layers/focus/`) | which foci are open and what each holds; the folder is the registry | authored, in each node's `focus.md` | [focus](focus.md) |

**Three ways a registry is maintained:** *generated* (by script, when every column can be computed), *AI-maintained* (when a column needs judgment: a description, a summary) and *authored* (the human, with the AI drafting, for decisions that live nowhere else). The table's column is the default a build ships; a sphere's own frame for a registry can choose differently.

**Layer contracts** — **proven**: every layer has a `contract.md` at its root declaring its `depth`, what it `depends_on` and `holds`, the `interface` any replacement must honor, and what it `requires` to travel with it (helper scripts included). The layer registry is built by collecting them, so a new layer becomes visible by having a contract, not by someone remembering to add a line.

**The surface registry** — _unexercised_: surface is defined by a property, not an audience. It's the always-latest layer of materialized views and exchanged things. Each space is described on three independent axes: **kind** (projections, state, raw, inbox, outbox), **visibility** (private, protected or public; private by default) and **flatness** (one always-latest copy every window sees). Kind isn't visibility: a page rendered for a person isn't thereby public. Each space keeps a `_legacy/` folder for retired items (see [projections](projections.md)).

## Guarantees

1. **Every registry is checked by the tooling, however it's maintained.** *Why:* an instruction to "rebuild this at every ground" is a habit, and habits lapse; a registry that said so went months without being rebuilt, with nothing noticing.
2. **A check reports and offers a fix; it never blocks the ground.** *Why:* a check that stops work gets disabled; a check that offers a fix gets used. The checks: structure (contracts and folders match), freshness (a view was rebuilt after its sources changed), references (every link resolves), shape (every node has its parts, as `core/shapes` declares), and the manifest ([structure-check](../common/core/protocol/frames/readable-substrate/structure-check.md), [manifest-check](../common/core/protocol/frames/readable-substrate/manifest-check.md)).
3. **Convention over configuration.** — **proven** Every part has a standard shape it's assumed to have (a layer has a contract, a projection a registered home, a finished thing an `archived/` folder). Conforming costs nothing; **deviation is explicit,** a configured exception, never a silent one. *Why:* a sphere seeded from another comes up working because it follows the same conventions.
4. **Finished things move out of the way.** A finished node gets a final status *and moves* into an `archived/` folder beside where it lived, so the sphere scans only what's in play. References use names, not paths, so they still resolve.
5. **Stable interface, swappable implementation.** — _designed; swapping unexercised_ The interface a part must honor is written down in its registry; the implementation behind it can vary. **Name the interface, or it isn't swappable.** This is how spheres grow their own way and still work with each other (see [replication](replication.md)).
6. **Placement follows from two questions, never case by case.** *Source or view?* A registry over items with their own files is a view; it's a source only when its items have no other home. *Where must a view be seen?* With its items by default; in `core/` if it's needed before anything else loads; in `surface/state/` if it must show live state across foci. Fast-changing runtime state is neither a registry nor committed: it's a disposable side file. — _unexercised_
7. **Structural registries belong to the framework; content registries to their domain.** Don't centralize content registries, and don't scatter structural ones. **"Registry" means these indexes only;** live data one tracks is state, in `surface/state/`.
8. **Authored registries are reconciled.** They store only the human's decisions, compute everything else, and at ground are checked against the facts beside them, with mismatches put to the human as questions.
9. **Human-facing views are committed; machine-only caches never are.** A person browsing the folder can read the work index or the layer registry without running anything; a cache only creates merge conflicts. — _unexercised_
10. **Views follow the files.** Wherever it can, a view is computed when it's looked at; the few stored as lists are updated at ground, only for the lines whose nodes that ground touched. **A conflict in a committed view is never resolved by hand:** it's rebuilt from the merged sources.
11. **Every view says it's a view:** that it's generated, what from, and not to edit it. **Hand edits are caught, not lost:** the next ground notices and asks where the change belongs. *Why:* people edit what they can see.
12. **Registries stay lean:** a name, a line and a pointer, never content copied from what they list. For a non-technical human, they exist but are never mentioned.

## How it fits

- **[Protocol](protocol.md):** each registry's frame decides how it's maintained; the protocol registry is checked against the frames both ways.
- **[Loading](loading.md):** the manifest is the capabilities registry, and the reason a window starts small.
- **[Nodes](nodes.md):** indexes are generated from node frontmatter; the shape check reads `core/shapes`.
- **[State](state.md):** registries rebuild at ground from what's committed.
- **[Focus](focus.md):** the focus folder is the authored registry of what's open.
- **[Replication](replication.md):** a layer's contract and `requires` are what let it travel and come up working.

## Senses — _unexercised_

`check-failed` (something deviates from a convention without a configured exception) and `stale-found` (a generated view no longer matches what it's built from). A structural change rebuilds its registry in the same ground; neither is a sense.
