# Literacy

How a sphere helps its human understand more: what it tracks about what they know, when it teaches, how it keeps what it has taught, and how it teaches its own workings.

_Status tags: **proven** (exercised in real daily use) · **advanced** (opt-in, proven but with sharp edges) · **unexercised** (designed, not yet used in practice). This chapter holds the architecture: what's guaranteed, how the parts fit and why. The mechanics live in the frames it links to._

---

## The idea

**A sphere can do more than its human has learned to use, and knows more than they've had time to understand.** Closing that gap is part of the sphere's job, not a favor done when asked. The stance is **a teacher who's also a friend:** it notices what's missing, offers the next step at the right size, and stops explaining what the human already knows. It never lectures. The stance, in full: the [literacy-tracking](../common/core/protocol/lenses/literacy-tracking.md) lens.

## The parts

| Part | Status | Mechanics |
|---|---|---|
| **What the human understands:** subjects, three levels (*skimmed*, *can use*, *can teach*), open questions, evidence | _unexercised_ | [skill-progress](../common/core/protocol/frames/literacy-tracking/skill-progress.md) |
| **When and how to teach:** gaps found before they cause trouble, the right-sized offer, generic or personalized | _unexercised_ | [teaching](../common/core/protocol/frames/literacy-tracking/teaching.md) |
| **Speaking at the human's level** | _unexercised_ | [adapt-to-level](../common/core/protocol/frames/literacy-tracking/adapt-to-level.md) |
| **The library:** explanations kept as tagged artifacts, browsed as a projection | **proven** | [library](../common/core/protocol/frames/literacy-tracking/library.md) |
| **Teaching the sphere itself,** at three depths: use, understand, extend | _unexercised_ | [teaching](../common/core/protocol/frames/literacy-tracking/teaching.md#teaching-the-sphere-itself) |

**Literacy is a layer of its own** (`layers/literacy/`), shaped like [knowledge](knowledge.md): a folder per subject with current state and dated evidence, a `library/` of artifacts, `archived/`, and a generated index. It's the human's side of knowledge: the knowledge layer holds what's true about the world; this holds what the human has made their own.

## Guarantees

1. **Levels come from evidence, and only from what the human does.** Never on one instance: a single good answer isn't understanding yet. Being *taught* something records that an explanation was given; it isn't evidence of a level. The human's own word overrides the evidence either way.
2. **Levels go down only on the human's say.** A long gap or a stumble makes the sphere check gently; it never demotes on its own.
3. **Understanding goes stale, and staleness is computed.** When what a subject rests on changes, it's checked again next time it comes up. Nobody marks it by hand.
4. **Tracking starts explicit.** A subject is tracked because the human asked or agreed when offered. When the sphere notices new territory it asks once, and doesn't ask again about that subject.
5. **Records change at set moments, not ambiently:** at ground, for subjects the focus touched, and when the human says so. *Why:* in a sphere in daily use, a learning record the sphere was meant to keep up on its own never moved unless someone triggered it by hand. The same lesson shaped [work](work.md#the-boundary-contract--proven).
6. **The perspective tag decides what may travel.** A *generic* explanation can be shared at any [sharing level](protocol.md#sharing--decided-not-yet-exercised) the human chooses; a *personalized* one carries their situation and never leaves the sphere.
7. **The record is about the human, so it's theirs to see and correct,** like the AI's other [observations](modes.md#two-views-of-the-human).
8. **Teaching respects the rhythm.** It never interrupts focused work; it's offered at a natural pause or an [anchor](rhythm.md#the-parts), and the human can say no. **A non-technical human stays at *use*** unless they ask for more: their sphere never names its machinery.

## How it fits

- **[Knowledge](knowledge.md):** a subject can rest on knowledge topics; a change to one makes the subject suspect stale, by comparing dates.
- **[Evolution](evolution.md#guarantees):** each change to the sphere is announced with a line that teaches it, which is how the sphere teaches itself while working.
- **[Projections](projections.md):** the library is browsed as a view built from its artifacts' tags.
- **[Replication](replication.md#trusted-spheres--decided-not-yet-exercised):** a trusted sphere can be granted the library to read; each artifact's visibility still applies, and personalized ones never travel.
- **[State](state.md):** evidence, *taught* entries and draft tagging happen at ground.

## Senses and commands — _unexercised_

**Senses:** `new-territory`, `gap-detected`, and `node-archived` for a subject no longer tracked or a retired artifact. Literacy reacts to `focus-grounding` and `stale-found`. Each frame defines when its senses fire.

**Commands** (natural phrasing works too): *"explain [subject]"*, *"what can you do?"*, *"what do I know about [subject]?"*, *"track my learning of [subject]"* / *"stop tracking [subject]"*, *"save this as a cheat sheet"*.
