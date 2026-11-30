# Knowledge

How a sphere keeps its model of the world it operates in: the people, places, things and situations that matter to its human, held as facts and reads that are sourced, dated and readable, and kept honest about how sure they are.

_Status tags: **proven** (exercised in real daily use) · **advanced** (opt-in, proven but with sharp edges) · **unexercised** (designed, not yet used in practice). This chapter holds the architecture: what's guaranteed, how the parts fit and why. The mechanics live in the frames it links to._

---

## The idea

A sphere holds three different kinds of thing, and keeps them apart:

| | What it is | Example | Lives in |
|---|---|---|---|
| **Understanding** | How the human thinks: meaning only they bring | *how I think about financial risk* | a [lens](protocol.md) |
| **Work** | What the human is changing | *rebalance the portfolio by March* | [work](work.md) |
| **Knowledge** | How things are: facts the human and the AI can both hold | *the brokerage account holds 60% index funds, as of Oct 1* | the knowledge layer |

**Knowledge is reference.** It aims to be correct, so it carries where it came from and can go stale, and **when it's wrong, that's a bug: fix the fact.** A lens doesn't go wrong; it gets sharper. When something feels like both, split it. — **proven** Knowledge has to be the most trustworthy thing in a sphere, because everything else reasons from it. The stance, in full: the [knowledge](../common/core/protocol/lenses/knowledge.md) lens.

## The parts

| Part | Status | Mechanics |
|---|---|---|
| **The topic:** one thing worth knowing about, in one file, named by its namespace (`money.taxes.2025-return`); domains as name prefixes; facts, reads, history and sources | **proven** (shape) · naming _unexercised_ | [knowledge-capture](../common/core/protocol/frames/knowledge/knowledge-capture.md#the-topic) |
| **Grades:** where it came from (*verified*, *reported*, *stated*, *inferred*) and how firm (a fact or a read) | _unexercised_ | [knowledge-capture](../common/core/protocol/frames/knowledge/knowledge-capture.md#grades) |
| **Catching facts in conversation,** and offering them at ground | **proven** | [knowledge-capture](../common/core/protocol/frames/knowledge/knowledge-capture.md#what-gets-caught) |
| **Compiling from sources, refreshing, freshness,** correcting, retiring a domain | **proven** | [knowledge-compile](../common/core/protocol/frames/knowledge/knowledge-compile.md) |
| **Saying how sure** when stating something back | **proven** | [say-how-sure](../common/core/protocol/frames/knowledge/say-how-sure.md) |

```
layers/knowledge/
├── <topic>/          a topic, named by its full namespace: topic.md, an optional history.md, sources/
├── history/          narratives that span topics, append-only
└── index.md          generated: every domain and topic, and how they relate
```

**Builds ship starting domains** (a life build might start with health, money, home, people; a work build with domain, engineering and org), and a sphere grows its own.

## Guarantees

1. **Nothing is written into knowledge without the human's say.** Facts are offered and applied one at a time, on a yes; *"remember …"* is the human's say. — **proven**
2. **Knowledge informs; it never directs.** A corrected fact doesn't cascade the way a lens change does; it makes the next read right. What explicitly *cites* a fact (a plan's assumption, a work node's reference) is flagged when it changes: a reference kept honest, not a cascade.
3. **Every fact and read carries two grades,** where it came from and how firm it is, and its shape follows: a read stored as a fact misleads, a fact buried in prose can't be relied on. **An inference always names what it rests on,** so a guess never passes as ground truth. An uncited fact is flagged until it has a source.
4. **A read is still knowledge, not a lens.** *"My manager tends to favor revenue work"* is a low-certainty fact about the world, not the human's meaning. This is the boundary most often confused.
5. **Staleness is computed, and visible,** from a fact's age and how long its topic says facts stay fresh. Nobody marks it by hand. **A stale fact under a decision is refreshed first,** or said plainly to be stale, never relied on quietly.
6. **Unverified is said out loud.** *"Reported, not checked"*, *"that's my read."* A confident answer that turns out wrong costs more than an honest "I'm not sure."
7. **Capture defaults to silence.** It fires only on durable, high-confidence signals, and **never captures the AI's own conclusions,** which are inferences, not the human's knowledge. Candidates wait in the focus's *Now* until ground, so no separate list is kept.
8. **The human sees everything the sphere picked up.** Every candidate is offered, never a filtered few; what's kept is the human's call. A human who'd rather not see the batch can say so.
9. **A fact lives in one place.** The most specific topic wins; a fact spanning domains goes to the more general one; unclear placement is asked, never solved by storing it twice. *Why:* copies drift apart. Update before adding.
10. **The index is generated by tooling,** never by habit. *Why:* a registry rebuilt at every ground by instruction alone went months without being rebuilt.
11. **Knowledge stays home.** — **proven** It's the sphere's model of its human's world, and it never travels with an export: two spheres can share how they work without either showing what it knows (see [replication](replication.md)).
12. **Facts about other people** are kept only because the human chose to, never built up from everything that passes by; they never leave the sphere; and the human can read everything the sphere holds about anyone, because it's plain files.

## How it fits

- **[Nodes](nodes.md):** a topic is a node whose place is its name; a domain is a name prefix, not a folder.
- **[Work](work.md):** a fact's *current → intended* gap is often where a work node comes from; finished work is asked what it taught that should outlive it; a speculative maybe goes to [ideas](work.md#ideas-come-before-work--proven) instead.
- **[Literacy](literacy.md):** a tracked subject can rest on knowledge topics, and goes stale with them.
- **[Rhythm](rhythm.md):** the human's daily pattern is an *inferred* read like any other.
- **[Guardrails](guardrails.md):** *say how sure you are* ships with every sphere.
- **[Replication](replication.md):** what never travels.

## Senses and commands — _unexercised_

**Senses:** `stale-found` for a topic (a source it rests on changed; plans, tracked subjects and library artifacts react) and `knowledge-grade-conflict`. Knowledge reacts to `focus-grounding` and to `node-archived` for work.

**Commands** (natural phrasing works too): *"what do you know about [topic]?"*, *"remember [fact]"*, *"compile [topic] from [sources]"*, *"refresh [topic or domain]"*, *"is [topic] still current?"*
