# Agent trust

How an agent earns the right to do more of the work on its own, how that trust is measured and withdrawn, and how agents are put to work. This is about trust in agents. Trust between spheres is in [replication](replication.md#trusted-spheres--decided-not-yet-exercised).

_Status tags: **proven** (exercised in real daily use) · **advanced** (opt-in, proven but with sharp edges) · **unexercised** (designed, not yet used in practice). This chapter holds the architecture: what's guaranteed, how the parts fit and why. The mechanics live in the frames it links to._

---

## The idea

[Collaboration modes](modes.md#collaboration-modes--decided-not-yet-exercised) say who does a piece of work: the human only, together, supervised, or unattended. **Trust is what moves work along that line.** An agent that has done a kind of work well, many times, can be given more of it with less checking. **The ladder is the collaboration modes; there's no second scale.** The stance, in full: the [agent-trust](../common/core/protocol/lenses/agent-trust.md) lens.

## The parts

| Part | Status | Mechanics |
|---|---|---|
| **The trust ladder:** *together*, *supervised*, *unattended*, held per kind of work, with gates the work defines | **proven** | [trust-ladder](../common/core/protocol/frames/agent-trust/trust-ladder.md) |
| **Earning trust:** outcomes, reject reasons, the computed streak, promotion on the human's yes | **proven** | [trust-ladder](../common/core/protocol/frames/agent-trust/trust-ladder.md#earning-the-next-rung) |
| **Circuit breakers,** and the refit after any demotion | **proven** | [circuit-breakers](../common/core/protocol/frames/agent-trust/circuit-breakers.md) |
| **Agents:** where each is defined, its trust and its history, delegate or dispatch, teams, right-sized intelligence | _unexercised_ | [agent-definitions](../common/core/protocol/frames/agent-trust/agent-definitions.md) |
| **Always-on agents,** which surface what they did instead of gating every action | _planned_ | [agent-definitions](../common/core/protocol/frames/agent-trust/agent-definitions.md#always-on-agents) |

**Builds define the gates** for the work they're built for; the architecture defines only the ladder.

## Guarantees

1. **Trust is per agent and per kind of work, never global.** An agent trusted to tidy notes unattended isn't thereby trusted to draft emails. Every agent starts at *together* for everything.
2. **The human grants trust; the sphere never does.** Clean runs are the evidence, and the sphere may say an agent is a candidate. Trust moves one rung at a time.
3. **A run proceeds at the lower of what the agent has earned and what the human delegated** for this run. An agent that has earned *unattended* still works *together* when asked to.
4. **The guardrails don't move with trust.** However much an agent has earned, it drafts and waits for anything that needs the human's yes. The dial moves execution, never authority (see [human-is-highest](../common/core/protocol/lenses/human-is-highest.md)).
5. **Only the agent's own faults count against it.** A changed scope or a preference is the human's, not the agent's.
6. **The streak is computed, never stored,** from the agent's history since its last trust change. **Trust doesn't decay on a timer;** when the work's surroundings change, the human moves the agent down.
7. **A circuit breaker demotes at once, to *together*,** and the human is told on the most direct channel (see [rhythm](rhythm.md#guarantees)). Expanding its own scope, drifting from the request, breaking a guardrail, skipping a check and escalating again and again are breakers.
8. **A demotion is followed by a refit.** The sphere names the likely mismatch (the definition, what the sphere gives it, its tools) and proposes the change; the human decides. *Why:* counting a demotion as a miss and moving on leaves the same mismatch for the next run.
9. **Recording an outcome never blocks the work.** It happens alongside, like a focus's history at ground.
10. **An agent's run history never travels.** It lives in `core/records/agents/`, which [replication](replication.md) never exports, so an agent's definition can be shared without it.

## How it fits

- **[Modes](modes.md#collaboration-modes--decided-not-yet-exercised):** the rungs are the collaboration modes.
- **[Focus](focus.md):** each run works a [focus node](focus.md), usually a child of the one that delegated it, and its memory of the work is that node's history. *Delegate* (supervised, the human can attach) and *dispatch* (unattended, reports back) are the two ways to start one.
- **[Registries](registries.md#where-a-registry-lives--decided-not-yet-exercised):** every agent has a file in `core/ai/agents/`, at least a reference when its definition lives with what it's for; a generated index lists them.
- **[Evolution](evolution.md):** an agent corrected again and again for the same reason is a reflection finding about its definition, not its fault.
- **[Projections](projections.md):** outcomes can feed a view of how each agent is doing.

## Senses and commands — _unexercised_

**Senses:** `trust-candidate` and `circuit-breaker-tripped`. A run's outcome and a trust change are records in the agent's history, not senses (see [reactions](protocol.md#senses-and-reactions--decided-not-yet-exercised)).

**Commands** (natural phrasing works too): *"let [agent] run [kind of work] unattended"* (or *supervised*), *"take [agent] back to together for [kind of work]"*, *"how is [agent] doing?"*
