# Projections

How a sphere shows its state to people: rendered views of its files, such as dashboards, maps and pages, that are always honest about what they show and how fresh it is.

_Status tags: **proven** (exercised in real daily use) · **advanced** (opt-in, proven but with sharp edges) · **unexercised** (designed, not yet used in practice). This chapter holds the architecture: what's guaranteed, how the parts fit and why. The mechanics live in the frames it links to._

---

## The idea

A sphere's files are its truth, but files aren't how most people want to see their life or work. A **projection** is a view rendered from those files: a dashboard of work in motion, a map of growth over time, a home page that links everything. **A projection is never the source of truth.** If the picture and the files disagree, the files win, and the picture is fixed by re-rendering, never by editing. — **proven**

**Windows are the interaction boundary; projections are the communication boundary.** A window is the live conversation; a projection is the standing display the human comes back to, to audit and follow what's in motion, or to learn from reports and guides the sphere prepared. For a non-technical human, projections are the whole interface. The stance, in full: the [projections](../common/core/protocol/lenses/projections.md) lens.

## The parts

| Part | Status | Mechanics |
|---|---|---|
| **The projection node:** a definition in `layers/projections/`, a generated registry, an artifact in `surface/projections/`, the index page | **proven** | [projection-registry](../common/core/protocol/frames/projections/projection-registry.md) |
| **Freshness:** live, refreshed, snapshot or external, declared up front; what a view shows; every page saying what it is | **proven** | [projection-freshness](../common/core/protocol/frames/projections/projection-freshness.md) |
| **Static or served,** the local server, and input going back to the source | _unexercised_ | [projection-serving](../common/core/protocol/frames/projections/projection-serving.md) |
| **Templates:** extract and instantiate, one shared look, the one-shot template for snapshots, the stack | **proven** | [projection-templates](../common/core/protocol/frames/projections/projection-templates.md) |
| **Orphans, legacy and retired views** | _unexercised_ | [projection-registry](../common/core/protocol/frames/projections/projection-registry.md#orphans-and-legacy-views) |

**Three kinds of data, each with one home:** **source truth** in the layer that owns it (work, knowledge, focus, witness, lenses); **the definition** in the projection node, authored and committed; **derived view data** beside the artifact, a cache never committed. *Why:* before one sphere reorganized, its view data had ended up scattered across three places, and nobody could say which copy was current.

**Each part changes alone:** a new look is a template change, a new data source a definition change, a new audience a registry change.

```
surface/
├── projections.html     the index: every live projection, from the registry
├── projections/
│   ├── assets/          shared stylesheet, components, navigation, theme tokens, the markdown viewer
│   ├── _scratch/        one-time renders and focus previews; never registered
│   └── <namespace>/     one level by content type (me/, work/), each with <name>/ and a _legacy/
├── state/  raw/  inbox/  outbox/
```

## Guarantees

1. **A view never invents a fact.** A value no layer owns is a **missing fact:** give it an owner before a view shows it. A view that keeps its own data isn't a projection; it's a source, declared with a layer contract.
2. **A view shows what's been grounded,** rendered from the latest commit, never a focus's unsaved work. A focus previews its changes in `_scratch/`, marked as a preview.
3. **Staleness is visible on the page itself.** Every artifact says when it was rendered and from what, and a view past its freshness window says so where the reader is looking. *Why:* a dashboard once showed stale financial numbers silently, because its refresh step hadn't run; a stale view that looks current is the worst failure a projection can have.
4. **Live means live-fetch.** — **proven** A live view reads its sources when opened, with no copy inside it. *Why:* a dashboard with its data baked in silently stopped showing new entries; reading the source on open ended that class of drift. A live view relies on its sources' declared shape (`core/shapes`), changed together.
5. **Kinds aren't conflated.** A "live" view gone stale lies; a refreshed snapshot loses the moment it existed to keep, so refresh refuses a snapshot. **Don't over-refresh:** a snapshot that captures a moment well often beats a dashboard nobody keeps current.
6. **Live and refreshed renders take no AI judgment:** the same sources give the same page. Synthesis belongs to snapshots, done once, stamped with provenance, and frozen. A machine-readable mirror of a source is written by the same step as the source, never kept separately.
7. **Input goes back to the source, through the sphere,** and the view re-renders. A served view may write only the files its definition lists in `writes:`, following the [kinds of file](nodes.md#guarantees), and each accepted input is grounded as its own small change.
8. **A served view listens on this machine only,** so a private projection stays private. The sphere starts and stops the server; a non-technical human just asks (*"show my things"*) and gets a link.
9. **Everything is private by default.** A projection declares its sharing level like a [lens](protocol.md#guarantees); opening one up passes the outbound guard. Facts about other people never appear in a protected or public view unless the human includes them.
10. **The default stack needs nothing installed:** plain HTML, CSS and JavaScript, no build step, libraries saved locally, never loaded from the internet. Markdown is a first-class format. **Once it needs an app, it's no longer a projection:** it's an outside app reading the sphere (`kind: external`), which must declare how it stays current. Projections stay on the computer in 1.0.
11. **One look, and navigation from the registry.** Chrome is shared and themes vary by design tokens, never structure. Navigation is built from the registry, never hand-written into pages. *Why:* when each dashboard carried its own list of links, a new one stayed unlinked for a whole sitting.
12. **Extract a template on the third repetition, never before.** Earlier guesses at a pattern that doesn't exist yet.
13. **Provenance travels with the artifact.** — **proven** A copied or screenshotted view can still say where it came from and how old it is.
14. **Matter, not machinery.** Projections show the human's work, world and growth, never lenses, frames or git. For a non-technical human this is absolute; machinery views are an option only for people building their own sphere. **Witness views deserve care:** seeing your own growth is one of the warmest things a sphere offers.
15. **One-time renders stay unregistered until kept,** in `_scratch/`, cleared only when the human asks. Hand-built views from before are registered as `legacy: true` (refactor debt, not health), and retired ones move to their namespace's `_legacy/`.

## How it fits

- **[Registries](registries.md):** the projection registry is generated from definitions; surface is flatspace, described by kind, visibility and flatness.
- **[Nodes](nodes.md):** a projection is a node; a live view reads node frontmatter.
- **[Work](work.md):** the work dashboard is built from the work index; the witness view from the growth ledger.
- **[State](state.md):** a refreshed view re-renders at ground when its sources changed.
- **[Replication](replication.md):** only live views ship in a dehydrated seed; each projection's `sharing` decides.

## Senses and commands — _unexercised_

**Senses:** `projection-orphaned`, `projection-input`, `stale-found` for a projection, and `node-archived` for a retired one. Projections react to `focus-grounding`.

**Commands** (natural phrasing works too): *"show my things"*, *"list projections"*, *"refresh [projection]"*, *"refresh all"*, *"save this as a template"*, *"new [thing] from [template]"*, *"retire [projection]"*.
