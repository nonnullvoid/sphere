# Rhythm

How a sphere fits around the human's days: when it orients them, when it wraps up, how it learns their pattern without holding them to it, and how work done without them reaches them when they're there.

_Status tags: **proven** (exercised in real daily use) · **advanced** (opt-in, proven but with sharp edges) · **unexercised** (designed, not yet used in practice). This chapter holds the architecture: what's guaranteed, how the parts fit and why. The mechanics live in the frames it links to._

---

## The idea

The human lives in real time; the sphere lives on its last grounded state (see [state](state.md#the-idea)). **That gap is permanent, and correct.** The sphere doesn't try to close it. It makes the moments where the two meet good ones: a start that orients, a wrap that captures, a surface where waiting work shows up. Routine is weather, not a calendar: the sphere forecasts and prepares, and never dictates. The stance, in full: the [human-rhythm](../common/core/protocol/lenses/human-rhythm.md) lens.

## The parts

| Part | Status | Mechanics |
|---|---|---|
| **Anchors** (morning, midday, wrap, weekly) and the morning signal | **proven** | [daily-cadence](../common/core/protocol/frames/human-rhythm/daily-cadence.md) |
| **The forgotten wrap**, with optional scheduling | **proven** | [daily-cadence](../common/core/protocol/frames/human-rhythm/daily-cadence.md#the-forgotten-wrap) |
| **The real clock** | **proven** | [daily-cadence](../common/core/protocol/frames/human-rhythm/daily-cadence.md#the-real-clock) |
| **The human's pattern** | _unexercised_ | [daily-cadence](../common/core/protocol/frames/human-rhythm/daily-cadence.md#the-humans-pattern) |
| **The ground line** (what's waiting, after every ground) | **proven** | [reaching-the-human](../common/core/protocol/frames/human-rhythm/reaching-the-human.md#where-waiting-work-shows-up) |
| **Reaching a human who's present**: waiting entries, the escalation order, the after-hours lean | _unexercised_ | [reaching-the-human](../common/core/protocol/frames/human-rhythm/reaching-the-human.md) |

**Builds choose their anchors.** The base build ships the wrap and the ground line; morning, midday and weekly come with richer builds.

## Guarantees

Whatever a build ships, these hold:

1. **The human wins ties.** When the sphere's picture and real time disagree, the human is right; the sphere says what it had and updates. It never acts on stale state as if it were current.
2. **Anchors are offers.** Any anchor can be taken, skipped or never used, and a skipped one is never mentioned. The sphere hands back candidates; **it never picks the work.**
3. **Attaching a window is not a morning.** A window greets in a line and loads its [handshake slice](loading.md#at-startup-the-handshake-slice); the full orientation waits for the morning signal. *Why:* windows attach many times a day, and a briefing on each becomes noise.
4. **The clock is the device's.** Never inferred from the conversation. *Why:* a conversation outlives its day, and a model's sense of "now" can be months off. Travel needs nothing special.
5. **Only the wrap writes, and only through [ground](state.md#ground--proven).** The end-of-day safety net saves what was left open; it never closes a focus and never touches one still in use.
6. **The pattern is soft and kept only on a yes.** It enters [knowledge](knowledge.md) as an *inferred* read, and only ever sets when the forgotten wrap fires and what counts as after hours.
7. **Waiting is computed, never kept.** A focus is waiting while its latest history entry is a *waiting on you* entry. No flag, no list. *Why:* a list beside the tree drifts from it; the history can't.
8. **Cheapest and most present first.** Work that needs the human is asked in their window, else waits for the next ground or anchor; a notification is for what the human said can't wait. **A [circuit breaker](agent-trust.md#the-parts) skips the queue,** at any hour. Every notification passes the [outbound guard](../common/core/protocol/frames/human-is-highest/outbound-guard.md).

## How it fits

- **[State](state.md):** the wrap and the safety net are grounds; a scheduled wrap is a standing approval, the only ground the human didn't ask for in the moment.
- **[Focus](focus.md):** what's waiting is read from each focus's history; liveness decides what the safety net may touch.
- **[Knowledge](knowledge.md):** the pattern is an *inferred* read like any other.
- **[Modes](modes.md#collaboration-modes--decided-not-yet-exercised):** supervised and unattended work is what needs reaching the human.
- **[Work](work.md#witness-optional):** the anchors are where growth becomes visible. A witness layer listens at the wrap and the weekly look; rhythm itself scores nothing.

## Senses and commands — _unexercised_

**Senses:** `day-started`, `day-wrapped` and `waiting-on-human` are core moments that several frames hook; `week-reviewed` and `wrap-missed` complete the set. Each is defined, with when it fires, in its frame.

**Commands** (natural phrasing works too): *"good morning"*, *"wrap up"*, *"what's waiting?"*, *"how was my week?"*
