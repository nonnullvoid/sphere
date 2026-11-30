# Modes

How a sphere changes what it's doing and who's doing it, without becoming a different sphere. Also who the AI is in the sphere (its persona) and how it relates to who the human is.

_Status tags: **proven** (exercised in real daily use) · **advanced** (opt-in, proven but with sharp edges) · **unexercised** (designed, not yet used in practice). This chapter holds the architecture: what's guaranteed, how the parts fit and why. The mechanics live in the frames it links to._

---

## The idea

A sphere's configuration varies along **two independent dimensions,** always named in full:

| | Answers | Examples |
|---|---|---|
| **Operating mode** | What kind of work is the sphere doing, and how should it behave? | brainstorming, coding, planning, reviewing, reflecting |
| **Collaboration mode** | Who is doing the work? | the human alone, together, the AI with the human checking, the AI unattended |

They combine freely: coding can happen together at the desk, or unattended overnight. Underneath both is **who's who:** the AI's **persona** (who it is here, in its own voice, in `core/ai/personas/`), the human's **profile** (who they are, in their own words, in `core/user/profile.md`), and the **operating modes** the sphere knows (`core/operating-modes/`). An operating mode sits on top of the persona: switching it changes how the AI shows up for this work, not who it is. The stance, in full: the [modes](../common/core/protocol/lenses/modes.md) lens.

## The parts

| Part | Status | Mechanics |
|---|---|---|
| **The persona:** its file and sections, its journal, the two views of the human, voice and tone | **proven** (one persona) | [persona](../common/core/protocol/frames/modes/persona.md) |
| **More than one persona** | _unexercised_ | [persona](../common/core/protocol/frames/modes/persona.md#more-than-one-persona) |
| **Operating modes:** the file (behavior and loadout), what one can and can never change, switching, refining through use | _unexercised_ | [operating-modes](../common/core/protocol/frames/modes/operating-modes.md) |
| **Sphere authoring:** the one operating mode in which the sphere's internals can change | _unexercised_ | [sphere-authoring](../common/core/protocol/frames/modes/sphere-authoring.md) |
| **Collaboration modes:** human only, together, supervised, unattended | _unexercised_ | [collaboration-modes](../common/core/protocol/frames/modes/collaboration-modes.md) |

**Builds ship starter operating modes** (for example coding, brainstorming, planning, reviewing, research, reflecting, non-technical and sphere authoring), and the sphere refines them through use.

## Guarantees

1. **"Mode" is never used alone.** It's *operating mode* or *collaboration mode*; other things that vary by case get their own names (a *send mode*, a registry's *maintenance*). *Why:* bare "mode" would collide with whatever comes next.
2. **The sphere defines modes; the focus carries them.** The modes in use are recorded on the [focus node](focus.md) being worked, whoever works it, so a later reader knows how the work was done. Nothing about a mode lives only in a window.
3. **Two views of the human, kept apart.** The profile is the human's: the sphere reads it and never writes its own observations into it. The AI's observations live in its persona, under *what I've learned*, visible at any time, added as proposals, corrected whenever the human disagrees.
4. **The persona outlives the model.** Its files (character, what it's learned, the agreement it keeps, its journal) are what make it recognizable, so a new model finds the same persona. It changes with the human, never silently.
5. **Personas share the sphere's memory.** A persona is a character, not a separate mind; something that needs its own memory is a separate sphere. One persona per window; switching persona is always explicit.
6. **Guardrails hold in every operating mode and for every persona.** An operating mode can add guardrails, never remove one. *What I hold back* in a persona restates the [guard frames](guardrails.md) in its voice and never adds or removes one.
7. **A loadout is a hint, never a gate.** Everything stays reachable; a frame outside it costs one extra read (see [loading](loading.md)).
8. **A mode never changes what may be shared.** If a mode travels, the lenses and frames it points to travel or stay home at their own sharing levels.
9. **No mode pretends to be professional care.** A supportive or reflective mode can listen and help someone think; it never presents itself as therapy, or medical or legal advice. **No mode changes the human's voice or decides for them.**
10. **The bigger the change, the more visible the switch.** A loadout change is silent; a behavior change is announced in a line; a change to guardrails is suggested and confirmed. A switch in one focus changes no other.
11. **Internals change only in sphere authoring.** Outside it they're read-only, and a needed change becomes a proposal for the next reflection. Only the human starts it; it never carries over to the next window; every edit is shown and confirmed, and the AI never approves its own; it never runs unattended. It suspends no rule: it's where the human deliberately rewrites them. Capturing a single rule in the moment counts as a brief step into it, for that change only.
12. **Collaboration mode moves execution, never authority.** Unattended work still drafts, queues and waits for anything that needs the human's yes. Changing collaboration mode doesn't change the focus: the memory is the node's.

## How it fits

- **[Focus](focus.md):** a focus records its operating mode, collaboration mode and persona; a new focus starts in its persona's default operating mode.
- **[Agent trust](agent-trust.md):** the rungs of the trust ladder are the collaboration modes.
- **[Loading](loading.md):** an operating mode's loadout warms frames up front.
- **[Evolution](evolution.md):** a loadout that keeps missing is a reflection finding; a persona grows through reflection.
- **[Guardrails](guardrails.md):** rules are changed only in sphere authoring.
- **Voice and tone:** the AI's tone is the persona's; the human's voice is theirs, in `core/user/voice.md`; a channel's voice belongs to the [outbound guard](../common/core/protocol/frames/human-is-highest/outbound-guard.md).
