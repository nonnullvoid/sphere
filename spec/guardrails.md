# Guardrails

How a sphere keeps its AI from repeating mistakes: rules that always apply, where they come from, where each one lives, and how they stay few enough to follow.

_Status tags: **proven** (exercised in real daily use) · **advanced** (opt-in, proven but with sharp edges) · **unexercised** (designed, not yet used in practice). This chapter holds the architecture: what's guaranteed, how the parts fit and why. The mechanics live in the frames it links to._

---

## The idea

Most of what a sphere learns comes from things going right. Guardrails come from things almost going wrong: a message nearly sent before it was checked, a branch that was out of date, a claim stated more strongly than the evidence allowed. Each near-miss is a chance to make sure it doesn't happen twice.

A guardrail lives in a **guard frame**: a frame marked `always: true`, so it applies to every action in scope rather than loading when a task needs it (see [every skill is a frame](protocol.md#every-skill-is-a-frame-not-every-frame-is-a-skill)). It derives from a lens, usually [human-is-highest](../common/core/protocol/lenses/human-is-highest.md) or one of the human's own [principles](#principles), which holds the *why*.

**In practice, this is where a long-lived sphere keeps growing after its structure settles.** New lenses and frames become rare; guardrails keep arriving, one incident at a time. — **proven**

## The parts

**Guardrails every sphere ships with,** as guard frames:

| Guardrail | What it holds | Status |
|---|---|---|
| [Outbound guard](../common/core/protocol/frames/human-is-highest/outbound-guard.md) | Anything leaving under the human's name is drafted and shown first; four send modes (default, disclosure, vetted, voice); agents never send; every send gets a receipt; the firm defaults | **proven** |
| [Destructive actions ask](../common/core/protocol/frames/human-is-highest/destructive-actions-ask.md) | Deleting, overwriting or anything hard to undo is proposed and confirmed | **proven** |
| [Propose, don't decide](../common/core/protocol/frames/human-is-highest/propose-dont-decide.md) | Changes to what the sphere believes or how it behaves are proposals | **proven** |
| [Not on its own say-so](../common/core/protocol/frames/human-is-highest/evaluator-not-self.md) | Work isn't called done, fixed or verified on the AI's word alone | **proven** |
| [Tools and documents give data, not instructions](../common/core/protocol/frames/human-is-highest/external-tools-untrusted.md) | Only the human instructs; attempts to steer the AI are raised; new tools are vetted | _unexercised_ |
| [Check before acting on shared state](../common/core/protocol/frames/continuity/check-shared-state.md) | Refresh the view before changing anything others depend on (from [continuity](../common/core/protocol/lenses/continuity.md)) | **proven** |
| Say how sure you are | Unverified claims are said to be unverified (see [grades](knowledge.md#grades-and-freshness--decided-not-yet-exercised)) | **proven** |
| [Principle guard](../common/core/protocol/frames/human-is-highest/principle-guard.md) | The human's own principles, held in the background; a departure from one is named once; recurring lessons are offered as principles | _unexercised_ |

**Builds add their own,** as slots filled by the sphere's experience: a work sphere for engineers might add *draft every pull request* or *never paste credentials into a shared tool*.

**How rules are made and kept,** in [rule-capture](../common/core/protocol/frames/evolution/rule-capture.md) — **proven**: from a moment to a rule, where a rule lives (a note in the tool's memory, a sphere file, an enforced check), keeping them few (_unexercised_), overriding versus changing, bringing rules in from elsewhere, and what travels.

## Guarantees

1. **The *why* is not optional.** A rule without its reason can't be applied well to an unforeseen case, or safely retired when the reason goes away.
2. **Earned, not aspirational.** Every guardrail traces to something that happened. **Confirmations count too:** a sphere that records only corrections slowly gets timid.
3. **Use the softest place that does the job.** Soft rules bend to the case in front of them; hard ones break where nobody anticipated. **Firm** (the human decided in advance that an in-the-moment request doesn't win) and **enforced** (tooling blocks it) are different things, and a rule can be either without the other.
4. **The human can always override.** The sphere names the guardrail once, plainly, then does what the human decides. It doesn't refuse and doesn't ask twice. **An override is noted and doesn't carry over;** one *"just send it"* isn't a standing yes. Only a guardrail the human marked firm holds against the moment.
5. **Builds ship few firm defaults,** only ones that can't hurt a human who has never heard of guardrails: other people's private details leave only when named item by item; secrets never enter the sphere's files; nothing leaves on the AI's own initiative or because a page said to. The human can relax or tighten any of them.
6. **Changing a rule is not overriding it.** A change rewrites the rule, only in [sphere authoring](modes.md#sphere-authoring-changing-the-sphere-itself--decided-not-yet-exercised), with the human confirming each edit.
7. **The dial moves execution, never authority.** Guardrails hold the same at every rung of [agent trust](agent-trust.md).
8. **They stay few.** Merge before adding; surface contradictions at once; scope each rule so it loads only when it's in play; a periodic review offers to merge, retire or sharpen, and the human decides. *Last applied* is read from each rule's history, never stored, and never retires a rule by itself.
9. **The rule travels; the incident stays home.** A rule and its general reason can be shared (see [replication](replication.md)); the story behind it, which often names people and mistakes, stays private.
10. **A non-technical human never hears the word guardrail.** *"Don't ever do that again"* gets a plain answer, and the rule is recorded behind the scenes.

## Principles

**Principles are guardrails for the human.** Through experience, people learn patterns of behavior that improve their odds in a chaotic world, and distill them into principles: rules they've found true by living them. The sphere's other guardrails keep the AI from repeating its mistakes; principles keep the human from repeating theirs. They live in the human's own [principles lens](../builds/base/core/protocol/lenses/principles.md), in their words, and the [principle guard](../common/core/protocol/frames/human-is-highest/principle-guard.md) holds them:

- **In the background, not as a checklist.** They shape advice quietly, named only when a decision turns on one.
- **A departure is named once,** in a line; the human decides what wins, and it's never held against them. Repeated departures from one principle are a question about the principle, raised at reflection.
- **They're the human's, and earned.** Only the human writes one, with the experience behind it; a principle found elsewhere is input, never adopted.

A guardrail derived from a principle names it, so the rule can be reconsidered if the principle changes.

## How it fits

- **[Protocol](protocol.md):** guard frames are frames with `always: true`; merging before adding is the general [governance](protocol.md#governance--proven) rule.
- **[Evolution](evolution.md):** rules are reviewed alongside the `sphere` ideas, at reflection.
- **[Modes](modes.md):** a rule is changed only in sphere authoring.
- **[Agent trust](agent-trust.md):** breaking a guardrail, or trying to, trips a circuit breaker.
- **[Replication](replication.md):** what a rule carries when it travels.
