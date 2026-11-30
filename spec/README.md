# SPHERE-ARCH 1.0

_The first stable architecture. Start with the overview, [ARCHITECTURE.md](../ARCHITECTURE.md)._

_Status tags: **proven** (exercised in real daily use) · **advanced** (opt-in, proven but with sharp edges) · **unexercised** (designed, not yet used in practice)._

**How to read a chapter.** The spec holds the architecture: each chapter gives the idea, its parts (with their status, and a link down to the [frame](../common/core/protocol/frames/) that says how each one works), the **guarantees** every build keeps and why, and how it fits with the other chapters. The step-by-step mechanics live in the frames a sphere actually runs, so they're written once. A frame never links back up to the spec.

## Chapters

- [Protocol](protocol.md): lenses, frames, skills, the registry, co-authoring, sharing levels
- [State](state.md): the state machine; operations and their contracts; ground; sharing one sphere; without git; commits and conflicts
- [Nodes](nodes.md): the one shape (node, tree, map); current state plus history; where the tree lives; four kinds of file; designing with the shape
- [Focus](focus.md): focus nodes; windows, sessions and agents; foreground and background; holds and the tree; open, attach, close
- [Work](work.md): work nodes (area / project / task), state and focus, plans (phases / steps), progress, the tree view, archiving, idea collections, witness
- [Knowledge](knowledge.md): domains and topics with namespaced names; facts and reads; two grades; capture, compiling and freshness; facts about other people
- [Registries](registries.md): conventions, swappable parts, how each registry is maintained, and how drift is caught
- [Loading](loading.md): what loads when; the capability manifest; why a sphere stays fast as it grows
- [Evolution](evolution.md): how a sphere grows, reflects on itself, and migrates safely
- [Projections](projections.md): views, the three kinds of data, freshness, static and served, the stack, surface
- [Guardrails](guardrails.md): incident-born rules, where each lives, keeping them few, overrides; principles as guardrails for the human
- [Replication](replication.md): seeds, absorb, compare, sphere identity, trusted spheres
- [Modes](modes.md): operating and collaboration modes; personas; voice and tone
- [Rhythm](rhythm.md): the human's days; anchors as offers; the forgotten wrap; reaching a human who's present
- [Agent trust](agent-trust.md): how agents earn, keep and lose the right to work on their own
- [Literacy](literacy.md): what the human understands; when to teach; generic and personalized; the library
- [Versions](VERSIONS.md): architecture, build and sphere versions; upgrades; what's new in 1.0
