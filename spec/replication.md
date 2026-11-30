# Replication

How spheres reproduce and learn from each other: what can leave a sphere, how a new sphere starts from another, and how one sphere safely takes in what another learned.

_Status tags: **proven** (exercised in real daily use) · **advanced** (opt-in, proven but with sharp edges) · **unexercised** (designed, not yet used in practice). This chapter holds the architecture: what's guaranteed, how the parts fit and why. The mechanics live in the frames it links to._

---

## The idea

A sphere holds two very different kinds of thing. **Its shape** is the structure: lenses about how sphere mechanics work, frames, registries, templates. **Its substance** is the life: the human's work, knowledge, principles, history. The shape can be shared, and is how good ideas spread between spheres. The substance never leaves.

**Data stays home. Protocol travels.**

**Compose, don't prescribe.** What travels is the shape, never the filled-in form: an absorbed lens about planning a garden brings the way of thinking about it, not the other sphere's garden. That's also a test of how a capability was written: **if it only works the way its author used it, it was written as a personal artifact, not a pattern,** and it won't travel. **If sharing something would drag data with it, it's coupled wrong:** decouple the capability, don't leak the data. The stance, in full: the [replication](../common/core/protocol/lenses/replication.md) lens.

## The parts

| Part | Status | Mechanics |
|---|---|---|
| **What never travels, what can, and to whom** | **proven** | [export-contract](../common/core/protocol/frames/replication/export-contract.md#what-never-travels) |
| **Grains:** whole sphere, lens cluster, single frame | **proven** | [export-contract](../common/core/protocol/frames/replication/export-contract.md#grains) |
| **Seeds,** bare or dehydrated, built from an allowlist, leak-scanned, staged in `surface/outbox/`, with provenance | **proven** (scripted, both grains) | [export-contract](../common/core/protocol/frames/replication/export-contract.md#building-a-seed) |
| **Sphere identity:** id (UUID v7), name, version, `born_from` | _unexercised_ | [sphere-identity](../common/core/protocol/frames/replication/sphere-identity.md) |
| **Init:** the first conversation, filling the empty slots | partly exercised | [export-contract](../common/core/protocol/frames/replication/export-contract.md#starting-a-sphere-init), and each build's `core/init.md` |
| **Absorb** another sphere's items, and **compare** two spheres' shapes | _unexercised_ | [export-contract](../common/core/protocol/frames/replication/export-contract.md#taking-something-in-absorb) |
| **Upgrading from a newer build:** absorb's *same source, newer version* case, on the sphere's own lineage | _unexercised_ | [versions](VERSIONS.md) |
| **Trusted spheres** and **the network** | _unexercised_, not yet framed | below |

## Guarantees

1. **The substance never travels** unless the human names a specific item and approves it: the human's profile, voice and principles; the AI's personas; focus nodes, records and decisions; everything in `layers/`; rendered views; private lenses and the frames that inherit their level; facts about other people; the incidents behind guardrails.
2. **Each export carries only what its audience may see.** Public lenses and frames go to anyone; protected ones only to recipients the human chooses at the time.
3. **A seed is assembled from an allowlist, never scrubbed.** *Why:* copy-then-delete fails quietly; one stray file in an unexpected folder survives every cleanup pass and ships. An allowlist can't leak what it never listed. Then a leak scan (against private patterns kept in a file that never travels), a staged copy the human can read, and the outbound guard.
4. **History stays home by placement.** — **proven** A lens or frame keeps at most a short changelog; the story of why it changed lives in `core/records/`, which never travels; examples use roles, not names. *Why:* when one sphere in daily use first ran its seed script, about four in ten exported files held something identifying, mostly in revision histories.
5. **Generated files never travel.** The receiving sphere rebuilds the manifest, any startup bundle and every index from its own files. *Why:* they describe the sphere that built them.
6. **Builds ship dehydrated,** with empty-state data files, so *clone it and it works.* Only live views can ship that way: a view with data baked into it stays home.
7. **Pick the smallest grain that carries the capability.** A frame carries its own mechanics, so it can travel alone and attach to the receiver's lens.
8. **Everything absorbed is untrusted until the human accepts it.** Absorbing only produces proposals, item by item (adopt, adapt, skip); nothing in an incoming seed is run or followed while it's read; an overlap with something here is shown side by side, never merged blind; the receiving sphere de-noises what it takes. Provenance is kept in `core/records/absorbed.md`.
9. **Identity is born once.** The id never changes; `born_from` records the architecture and build (or parent sphere) a sphere started from. **A sphere is never required to conform** to an architecture: which it resembles today is worked out by compare, not declared. `core/identity.json` travels in every export; it names the sphere and nothing about its human.
10. **Upgrading never overwrites.** A newer build's changes are proposed against the sphere as it is now; a sphere that has grown its own way keeps it.
11. **Replication isn't forking.** A [fork](evolution.md) rebuilds your own sphere alongside the old; replication moves capabilities between spheres.

## Trusted spheres — _unexercised_

Spheres can let other spheres in, in specific and limited ways: one person's sphere helping look after a partner's, keeping its machinery healthy and offering improvements, with authority the partner's sphere granted. **Every sphere decides whom it trusts,** and keeps that list itself.

- **Trust starts at nothing.** A trusted sphere does only what it was explicitly granted, and grants are specific: reading projections, proposing changes, fixing drift, receiving protected lenses, reading [library](literacy.md#the-parts) artifacts.
- **Changes arrive as proposals,** unless direct changes were specifically granted; the trusting human still decides.
- **Everything a trusted sphere does is recorded** in the trusting sphere, in plain words its human can read.
- **Any grant can be narrowed or revoked at any time,** immediately. Trust given is never trust owed, and it's one-way.
- **Honest limit:** until spheres can prove their identity ([signing](../common/core/protocol/frames/replication/sphere-identity.md#signing-later) is planned as a new version of the identity frame), trust rests on how the humans set up access. That's sound between people who share a home or a machine; across a network, signing is what makes it safe.

For a non-technical human, all of it happens in plain words: *"Sam's sphere can suggest changes and keep things tidy. Want to change that?"*

## The network — _unexercised_

Everything above is file-level: one sphere hands something to another. A **network** is a standing connection between spheres that stay live to each other. A sphere on one is a node, and what it offers is open-ended (lenses and frames, documents, live views, files, tools other agents can call, running apps), taken in three ways: **absorb** (into your own protocol, always gated), **consume** (read-only), and **invoke** (governed like any outside tool). Connection comes in steps, each more automated: advertise, browse, a supervised sync, auto-sync.

- **Gathering can be autonomous; changing your own sphere never is.** Acquiring a capability means pulling it, inert and stamped with where it came from, into a staging area, and can run unattended. Assimilating it always goes through absorb and the human's yes. It's the same rule as for agents: [the dial moves execution, never authority](guardrails.md#guarantees).
- **Visibility is enforced at the catalog.** A catalog shows each requesting sphere only what it may see; nothing relies on the other side choosing not to look.
- **Hosting adds exposure,** governed by the sharing levels and that service's own guards.

**Transport:** today, seeds move as files. A network would need a service exposing a sphere's protocol and chosen offerings, never its data. _Nothing is built yet, and this chapter promises nothing beyond the boundary: whatever the transport, data stays home._

## How it fits

- **[Protocol](protocol.md#guarantees):** sharing levels decide what each export may carry; [skill frames](protocol.md#the-parts) export as plain skills.
- **[Registries](registries.md):** each layer's contract names what it contributes to a seed (`requires:`).
- **[Loading](loading.md):** the runtime scaffold travels, so a new sphere comes up already fast and checked.
- **[Knowledge](knowledge.md):** knowledge stays home.
- **[Versions](VERSIONS.md):** a build's upgrade note is what absorb proposes from.

## Commands

Replication has no senses: packaging, seeding, absorbing and comparing are records. *"Seed [bare | dehydrated] to …"*, *"export [lens or frame]"*, *"init"*, *"absorb [source]"*, *"compare [other]"*, or the same in plain words.
