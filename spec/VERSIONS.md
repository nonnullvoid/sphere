# Versions

How the architecture, the builds and each sphere are versioned, and how a sphere takes in what a newer version offers without being forced to.

_Status tags: **proven** (exercised in real daily use) · **advanced** (opt-in, proven but with sharp edges) · **unexercised** (designed, not yet used in practice)._

---

## Kinds of version

| What's versioned | Scheme | Who sets it | Example |
|---|---|---|---|
| **The architecture**: this spec | `SPHERE-ARCH major.minor` | the published repository | `SPHERE-ARCH 1.0` |
| **A build**: a ready-to-use sphere in the repository | semantic versioning, per build | the published repository | `base 1.0.0` |
| **A release**: every build, zipped and ready to download | `vmajor.minor.patch` | the published repository | `v1.0.0` |
| **A sphere**: one person's living sphere | its own tag, by its own scheme | the sphere, through its [`sphere-identity`](../common/core/protocol/frames/replication/sphere-identity.md) frame | `2026.10.3` |

They move independently. A build can get a bug-fix release without the architecture changing. A sphere's own version moves whenever its protocol changes, whatever happens upstream.

**A release is the shelf the builds sit on.** It carries every build at whatever version that build is at, and its notes say which. It moves whenever any build does, by as much as the build that moved most. `scripts/release` makes it, and its notes are kept in [`docs/releases/`](../docs/releases/).

---

## Architecture versions — _unexercised_

A published architecture version is a **reference point**: something a sphere can say it was born from, and something [compare](replication.md#guarantees) can measure a sphere against. **It is never a contract.** A sphere that has grown away from its architecture isn't out of compliance; it's simply further from that reference point, and compare can say how.

- **Major** (`1.0` → `2.0`): a structural change, where something an older sphere relies on works differently. Examples: files move, a core concept is redefined, a layout changes.
- **Minor** (`1.0` → `1.1`): additive. New chapters, new optional mechanics, new frames. Nothing an existing sphere relies on changes meaning.
- **Status tags move without a version change.** When something marked *unexercised* gets proven in real use, its tag is updated. That's a correction to the description, not a change to the architecture.
- **Deprecation is announced a version ahead.** Anything that will change in the next major version is marked deprecated in the current one, with what replaces it. A deprecated thing lives for one major version, following common practice, and is removed in the next.

## Build versions — _unexercised_

Each build in the repository is versioned on its own, with semantic versioning:

- **Patch:** fixes. A template renders correctly; a frame's wording is clarified.
- **Minor:** additions. A new projection, a new frame, a new optional layer.
- **Major:** a change that a sphere started from the previous version would need to absorb carefully. A layout change, or a frame that now behaves differently.

Every build records the architecture version it was built from. Builds also say plainly what they include, for example which layers ship and which words they use for saving (*ground* or *save*), so nobody has to infer it.

## A sphere's own version — _unexercised_

A sphere versions its own shape. How is up to its [`sphere-identity`](../common/core/protocol/frames/replication/sphere-identity.md) frame: by date, by counting protocol changes, or only at exports. **The default is `YYYY.MM.N`,** the Nth change to the sphere's protocol in that month, moving only when the protocol changes. Each version is a git tag, `sphere-<version>`, and the next one is computed from the tags; if `core/identity.json` disagrees with the latest tag, the tag wins. The version appears in `core/identity.json` and in every seed's provenance, so anything that came from the sphere can say which version of it.

---

## Upgrade notes

Every release of the architecture or a build ships an **upgrade note**. A living sphere reads it to decide what to take in:

```markdown
## base 1.1.0 — built from SPHERE-ARCH 1.0

### What changed
- Work dashboard shows `waiting_on` for paused nodes.

### Why
- Paused work was drifting into forgotten work.

### How a sphere can take this in
- Adopt the updated dashboard template. Your existing nodes need no changes.

### Breaking
- None.
```

**A sphere is never upgraded by overwriting.** Taking in a new version is [absorb](replication.md#guarantees) applied to the sphere's own lineage. The sphere reads the upgrade note, proposes each change against how it actually is now, and the human decides item by item. A sphere that has grown its own way keeps it.

---

## SPHERE-ARCH 1.0 — what's new since v0.1

The first public release (v0.1, April 2026) was an early sketch. It described a sphere with a single protocol file, layer registries kept by hand inside the orchestrator, and an untyped output folder.

**1.0 is the first stable architecture.** Almost none of it is invented for this release: it comes from two spheres in daily use over six months, including what broke along the way. Where something hasn't been proven yet, the chapters say so with their status tags.

**The spec holds the architecture; the frames hold the mechanics.** Each chapter gives the idea, its parts (with status, linking down to the frame that says how each works), the guarantees every build keeps and why, and how it fits with the rest. A frame never links up to the spec, so the two don't drift.

What's new:

- **Protocol:** lenses and frames. Frames derive from one or more lenses and declare the data they touch; every skill is a frame; frames aren't sorted into kinds, and a guard is one marked `always: true`; skills can be framed into a sphere. ([protocol](protocol.md))
- **State:** the sphere as a state machine on one branch, with two levels (the sphere, always its latest commit; each focus node, working ↔ grounded). Operations as contracts, no separate sync (ground pulls and pushes); the words belong to the build (*ground* technical, *save* non-technical) and the human; peek shows what's unsaved; reverts aimed by node and by kind of file; a short lock at ground; a gitless fallback with one focus in the foreground. ([state](state.md))
- **Nodes:** one shape for everything a sphere holds: a node (name, place, flat folder, one-line frontmatter, current state plus history), in a tree, linked across trees into a map; four kinds of file with one rule for several writers; new parts designed by fitting the shape before adding machinery. ([nodes](nodes.md))
- **Focus:** what the human is focusing on with the model, as a fourth tree of nodes (intention plus memory). Sessions and agents are two ways of working a focus node, told apart by who chooses each step. Foreground and background; holds instead of branches; four kinds of file with one rule for several writers; a tree where children carve the parent's hold and report up by appending; *open focus*, *attach*, *close focus*. The focus folder is the registry: three kinds of truth, three homes. ([focus](focus.md))
- **Work:** recursive work nodes with optional labels (area / project / task); separate state and focus; plans as a parallel, versioned hierarchy of phases and steps; plan asserted, progress measured; a tree view built from frontmatter; archiving; ideas in collections by topic until they graduate; witness themes that own the growth model, over a plain ledger. ([work](work.md))
- **Knowledge:** domains and topics with namespaced names; facts (firm) and reads (soft), each graded by source and firmness; capture discipline, compiling from sources, visible staleness; care for facts about other people. ([knowledge](knowledge.md))
- **Registries:** conventions over configuration; stable interfaces with swappable parts; maintained per registry, checked by tooling, however it's maintained; surface defined by property. ([registries](registries.md))
- **Loading:** four tiers (knowing-what eager, knowing-how lazy); a capability manifest; a governed floor; a window's cost scales with the task, not the sphere. ([loading](loading.md))
- **Evolution:** crystallization sized from one-off to refactor; reflection with four findings; migrations sized by blast radius (targeted, phased, fork). ([evolution](evolution.md))
- **Projections:** never the source of truth; three kinds of data (source truth, definition, derived cache); live-fetch views and deterministic renders; snapshots as a one-shot template; visible staleness, static vs served, a default stack that escalates. ([projections](projections.md))
- **Guardrails:** incident-born rules with reasons, earned not aspirational, kept few; each in the softest place that works (memory note, sphere file, enforced check); firm vs enforced; overrides noted and never carried over; principles as guardrails for the human, held in the background by the principle guard. Shipped guards in the common set: outbound (default / disclosure / vetted / voice), destructive actions, propose-don't-decide, not on its own say-so, tools give data not instructions, the principle guard. ([guardrails](guardrails.md))
- **Replication:** compose, don't prescribe; sharing levels with optional end dates; export grains (whole sphere, lens cluster, frame); allowlist-built seeds that carry the runtime scaffold and rebuild caches at init; only live views ship dehydrated; history stays home by placement; absorb sorted by provenance (update / new / conflict) with de-noising; sphere identity and lineage; trusted spheres; the network (absorb / consume / invoke; gathering autonomous, assimilation gated). ([replication](replication.md))
- **Modes:** two named dimensions, never bare "mode": **operating mode** (the kind of work, with behavior and a loadout) and **collaboration mode** (human only / together / supervised / unattended). The sphere defines them; the focus being worked carries them. Persona files are owned by the AI and outlive the model; the human's profile vs the AI's observations; three voice registers. **Sphere authoring** is the only operating mode where internals (lenses, frames, guardrails) can change: human-started, each edit confirmed, never unattended. ([modes](modes.md))
- **Rhythm:** routine as weather (forecast, never dictate); anchors as offers; a window attaching is not the morning; the forgotten wrap; the human's pattern, soft, with an after-hours bias; waiting work surfaced where the human is, cheapest channel first. ([rhythm](rhythm.md))
- **Agent trust:** per agent and kind of work; the ladder is the collaboration modes; earned by clean runs, promoted by the human, demoted by circuit breakers; the lower of earned and delegated wins; outcomes as a byproduct; delegate vs dispatch; right-sized intelligence. ([agent trust](agent-trust.md))
- **Literacy:** the sphere grows its human; understanding tracked per subject and taken for granted once shown; generic vs personalized decides what can be shared; a library of what's been taught; the sphere taught at three depths. ([literacy](literacy.md))

---

## Open questions

_None open._
