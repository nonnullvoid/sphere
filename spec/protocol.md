# Protocol

How a sphere holds what it understands about its human, the mechanics it derives from that understanding, and the vocabulary that invokes them.

_Status tags: **proven** (exercised in real daily use) · **advanced** (opt-in, proven but with sharp edges) · **unexercised** (designed, not yet used in practice). This chapter holds the architecture: what's guaranteed, how the parts fit and why. The mechanics live in the frames it links to._

---

## The idea

Skills and instructions tell an AI how to do a job. They don't give the human's own thinking anywhere to live, so it ends up in separate notes, disconnected from the behavior it should shape. A sphere gives it a home and connects it:

- **A lens holds why something matters to this person,** in their own understanding. It's the piece skills don't have.
- **A frame holds how the sphere acts on it:** when, what it reads and writes, step by step. Every skill is a frame.

```
Lens  ›  Frame  ›  Components
why      how       what it touches (data) and how it's invoked (vocabulary)
```

Three things follow:

1. **Understanding has a place where it operates,** not just notes the AI may or may not read.
2. **Lenses are acceptance criteria for work that has no test.** When the only measure of "good" is the human's judgment, the lens is that judgment, written down.
3. **One change cascades.** Change a belief once, and you know exactly which frames to revisit; with flat skills, the same belief is copied into several and they drift apart. — **proven**

**When a plain skill is enough:** a stable, one-off procedure doesn't need a lens. The split earns its keep when the same understanding drives several behaviors, or keeps changing. The stance, in full: the [sphere-framework](../common/core/protocol/lenses/sphere-framework.md) lens.

## The parts

| Part | Status | Mechanics |
|---|---|---|
| **Lens:** understanding from the human's own experience, co-authored, versioned | **proven** | [crystallization](../common/core/protocol/frames/evolution/crystallization.md#make-the-change) |
| **Frame:** mechanics derived from one or more lenses; components (data locations stay home, protocol entries travel) | **proven** | [crystallization](../common/core/protocol/frames/evolution/crystallization.md#make-the-change) |
| **Framing a skill:** copied in unchanged, registered, a lens offered | _unexercised_ | [crystallization](../common/core/protocol/frames/evolution/crystallization.md#make-the-change) |
| **The registry,** `protocol.md`: intents, abilities, commands, senses | **proven** | [protocol-registry](../common/core/protocol/frames/sphere-framework/protocol-registry.md) |
| **Senses and reactions** | _unexercised_ | [reactions](../common/core/protocol/frames/sphere-framework/reactions.md) |
| **Co-authoring, governance, the cascade** | **proven** | [crystallization](../common/core/protocol/frames/evolution/crystallization.md), [evolution](evolution.md) |
| **Sharing levels:** public, protected, private, optionally until a date | _unexercised_ | [export-contract](../common/core/protocol/frames/replication/export-contract.md) |

**The registry's terms:** an **intent** is something the human wants, stable over time (*know what's on my plate*); an **ability** serves an intent (*plan my day*); a **command** is words that invoke an ability; a **sense** is a moment or condition the sphere notices; a **reaction** is what a frame does when a sense fires, unasked.

**Three kinds of thing get confused:** a **moment** many frames hook (a focus opens, a ground begins: the core moments, about a dozen, every build has), a **condition** one frame notices (stale, conflicting), and a **record** of something the sphere did. Moments and conditions are senses; **a record is not.**

## Guarantees

1. **A lens holds understanding, not knowledge.** Understanding is meaning only the human brings; facts about the world belong in [knowledge](knowledge.md). When something feels like both, split it. **A lens could only have come from the human,** and that's its strength, not a hedge.
2. **Nothing is in force until the human confirms it.** A lens can be suggested by the human, an AI proposal or an observed pattern; the AI drafts, says where it's guessing, and iterates; it **never writes a lens or frame on its own initiative.** — **proven**
3. **A frame is self-sufficient to run.** Executing it never requires its lens. *Why:* that's what lets a sphere load frames often and lenses rarely ([loading](loading.md)).
4. **Frames compose; they don't inherit.** Several are active at once; intents, abilities and frames relate many-to-many, by reference. A frame can derive from several lenses, which is how two understandings are reconciled into one set of mechanics. A frame names the guards it passes through; it isn't filed under their lens. Variants of one activity live inside one frame.
5. **Frames aren't sorted into kinds.** A frame declares only what changes how it's used: `always: true` (it loads in every window: a **guard**), senses in its `protocol:` list (it reacts), or a `SKILL.md` (it works without the sphere, and travels as a plain skill). **The test of a skill:** it still works with the sphere taken away.
6. **Data stays home; protocol travels.** A frame declares the data it `reads` and `writes`, which never travel, apart from the protocol entries it defines, which do. That split is what lets a sphere share how it works without exposing what it holds.
7. **Commands are optional.** Plain words always work: the sphere matches them to an ability through its intents. A phrase used for the same ability a third time is offered as a command; the human decides. A sphere can run its whole life with none, which is how a non-technical build starts.
8. **There's no event bus; reactions are looked up, not listed.** A frame reacts in its When/do table; when a sense fires, `scripts/sphere reactions <sense>` gathers every matching row. *Why:* rows gathered into the manifest could be skipped by a model in a hurry; output the script hands over can't. A condition about a node carries its link (`stale-found knowledge:money.taxes`), so it reaches that tree's rows. A ground's reactions run before its commit, so what they write lands with the work that caused them.
9. **Changes cascade only as far as they need to.** A lens change re-evaluates its frames (`lens-shifted`); a frame change, its abilities, commands and reactions (`frame-shifted`). Often nothing changes; when something does, it's proposed. — **proven**
10. **Prefer updating to adding, at every level.** A new lens only for genuinely distinct understanding; a new frame only for structurally separate mechanics. When in doubt, the human decides. — **proven**
11. **A frame's identity is its name, not its path,** so grouping is organization only and never changes a frame's lens, cascade or exports. — **proven**
12. **Every lens has a sharing level,** proposed when it's created and private if nobody answers. A frame is never more open than its lens unless the human says so. A private lens still appears in an export as an empty slot: another sphere sees *that* it exists, never *what's in it*.
13. **The story of why lives in `core/records/`,** never in the shared file, which keeps at most a short changelog. A frame records the lens version it was derived against, so drift is checked without reading prose.
14. **For a non-technical human, the structure is present but never shown.** They never hear lens or frame; they see the sphere behave the way they asked.

## Layout and frontmatter — **proven** (shape)

```
core/protocol/
├── README.md          the vocabulary, in plain words
├── protocol.md        the registry
├── lenses/<lens>.md
└── frames/
    ├── <frame>.md                  flat until three related frames exist
    ├── <lens-family>/<frame>.md    then grouped by lens family
    ├── <lens-family>/<skill>/SKILL.md   a skill frame, in the Agent Skills format
    └── _unattached/                skills imported before any lens exists
```

**One frontmatter shape for every lens and frame,** in every sphere and build, declared in `core/shapes` and checked. The first key names the file (`lens:` or `frame:`); a frame's `lens:` lists what it derives from:

```yaml
frame: comms-guard
always: true                       # optional: a guard
lens: [outbound-comms]
derives_from: [outbound-comms@3]   # the lens version it follows
version: 2
version_note: Standing approvals now name their scope.
status: active                     # active | drafting | deprecated
updated: 2026-10-24
sharing: public                    # public | protected | private; optional until: <date>
reads: [layers/work]               # data locations: stay home
writes: []                         # empty is explicit
protocol: [I-trust-what-leaves, A-review-outbound, draft-left-unsent]   # travels
```

A lens carries `verified:` (the human confirmed this version) and `frames:` instead of `lens:`, `reads`, `writes` and `protocol`. A skill frame is standard [Agent Skills](https://agentskills.io/specification) frontmatter, with the same fields in `metadata`, prefixed `sphere-`, so it stays a valid skill everywhere.

## For an AI reading this sphere from outside — _unexercised_

A sphere's protocol is readable by another AI without access to anything else: `README.md` for the vocabulary, `protocol.md` for every intent, ability and command, `lenses/` for the understanding (shared lenses only; private ones are empty slots), `frames/` for the mechanics. **`layers/` and `surface/` are never part of what's shared.** The protocol is enough to understand *how* a sphere operates; what it operates *on* stays home. That's what makes [spheres working with spheres](replication.md#trusted-spheres--unexercised) possible.

## How it fits

- **[Loading](loading.md):** lenses and frames are tiered; guards are the kernel.
- **[Evolution](evolution.md):** how a capability is sized, proposed, made and announced.
- **[Registries](registries.md):** `protocol.md` is checked against the frames both ways.
- **[Replication](replication.md):** sharing levels decide what each export carries.
- **[Modes](modes.md):** how plainly the sphere talks about itself.
