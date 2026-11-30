# Nodes

The one shape a sphere is built from, and how to design with it. Every other chapter describes a tree made of this shape; this chapter describes the shape itself.

_Status tags: **proven** (exercised in real daily use) · **advanced** (opt-in, proven but with sharp edges) · **unexercised** (designed, not yet used in practice). This chapter holds the architecture: what's guaranteed, how the parts fit and why. The mechanics live in the frames it links to._

---

## The idea

Sphere began by borrowing from things that organize themselves well: nature, living organisms, systems, ant colonies. Building spheres in daily use, the same pattern kept turning up underneath. Work, knowledge, plans, focus and the protocol each arrived at the same small unit, arranged the same way. **That shape captures reality well, and it works for both people and AI:** a person can read it in a folder, and a model can walk it without loading everything.

It's a very old shape in computing, named once here so every part follows it on purpose, and so **new parts are designed by asking how they fit the shape** before inventing anything. — _the shape **proven** in work, knowledge and focus; named as one model, unexercised_

| | Is | In a sphere |
|---|---|---|
| **Node** | one thing, with its own folder and its own memory | a piece of work, a knowledge topic, a focus, a lens |
| **Tree** | nodes joined by one parent each, from broad to narrow | area → project → task |
| **DAG** | a tree where a node may have more than one parent, and nothing loops back | lens → frame |
| **Map** | links from a node in one tree to nodes in another | a focus that holds a piece of work and some knowledge |

The stance, in full: the [nodes](../common/core/protocol/lenses/nodes.md) lens.

## The parts

| Part | Status | Mechanics |
|---|---|---|
| **A node's parts:** name, place in its tree, a flat folder, one-line frontmatter, current state, history | **proven** | [node-shape](../common/core/protocol/frames/nodes/node-shape.md) |
| **Links** between trees (`tree:name`), and depth and promotion | **proven** | [node-shape](../common/core/protocol/frames/nodes/node-shape.md#links) |
| **Names:** one character set, a few named schemes, never reused | _unexercised_ | [node-names](../common/core/protocol/frames/nodes/node-names.md) |
| **Finishing a node:** archiving, and looking both ways first | _unexercised_ | [node-shape](../common/core/protocol/frames/nodes/node-shape.md#finishing-a-node) |
| **Four kinds of file:** current state, history, reference, generated | _unexercised_ | [kinds-of-file](../common/core/protocol/frames/nodes/kinds-of-file.md) |
| **Designing something new** by fitting it to the shape | _unexercised_ | [node-shape](../common/core/protocol/frames/nodes/node-shape.md#designing-something-new) |
| **The shape check,** reading each tree's declared frontmatter from `core/shapes` | _unexercised_ | [structure-check](../common/core/protocol/frames/readable-substrate/structure-check.md) |

**Where the shape already appears:**

| Tree | Node | Current state | History | Place in tree |
|---|---|---|---|---|
| [Work](work.md) | area → project → task | `work.md` | `progress.md` | `parent:` |
| [Plans](work.md) | plan → phase → step | `plan.md` | `history.md` | `parent:` between plans; phases and steps inside |
| [Knowledge](knowledge.md) | domain → topic | a topic's facts and reads | a section, or its own `history.md` once long | namespaced name |
| [Literacy](literacy.md) | subject | level and open questions, in `subject.md` | evidence, in the same file | namespaced name |
| [Ideas](work.md) | idea | the top of its one file | its capture and refinements, below | none: grouped by `topics:` |
| [Focus](focus.md) | sphere → pursuit → narrower pursuit | `focus.md` | `history.md` | `parent:` |
| [Understanding](protocol.md) | lens → frame (a DAG) | the lens or frame | its revision history | a frame's `lens:` |
| [Agents](agent-trust.md) | agent | `core/ai/agents/<agent>.md` | `core/records/agents/<agent>.md` | — |

The variations are deliberate and few: history can be a section of the same file while it stays short, or a separate file kept apart by placement when it must stay private.

## Guarantees

1. **Every living thing is a current-state file plus a history file.** — **proven** Current state answers *where does it stand?*; history answers *how did it get here?*, appended and never rewritten. Kept apart, current state stays short and history stays true.
2. **The tree is never in the folders.** Folders are flat. The tree lives in `parent:` for things that move (moving a node is editing one line) or in the name for things that rarely do (`money.taxes.2025-return`).
3. **A name is stable, and never reused,** even after its node is archived, because links resolve by name. A name that will change carries a number that won't (`f21-plumbing-quotes`).
4. **Understanding is the one DAG.** A frame can derive from several lenses; nothing loops back. *Why:* a frame that serves two understandings is better than two copies of it.
5. **Depth is a dial.** — **proven** A flat list is a tree one level deep; a node grows children only when something needs breaking down, and nothing changes shape when it does. Not everything starts as a node: a line in a list earns a folder when it needs its own memory.
6. **A link is meaning, stored once, at the end that makes it.** The reverse direction is computed. *Why:* a link stored at both ends drifts. Views draw the map; nobody edits the map itself.
7. **A finished node moves to `archived/`,** so the live folder holds only what's in play, and references still resolve. **Nothing is left orphaned:** before a node ends, its live children are asked about once (finish them too, move them up, or keep this open), and live nodes linking to it are named. A child is never ended silently. *Why:* one question at the moment of finishing costs less than finding the orphans later.
8. **Write only to what you hold.** Every file is current state (one writer: whoever holds it), history (anyone appends), reference (changed only on the human's yes) or generated (rebuilt, never written). *Why:* what goes wrong with several writers is two of them on one file rewritten in place.
9. **New structure fits the shape first.** A design that can't say what its node is, which tree, its current state and history, its links, its kinds of file, what's computed, and where it goes when finished is usually reaching for machinery (a queue, a second registry, a sync step) the shape would make unnecessary. When the shape really doesn't fit, the deviation is explicit and recorded.
10. **The shape check reports, never fixes or blocks,** and evolves with the frontmatter: each tree's shape is declared once in `core/shapes`, changed in the same commit as the tree.

## What isn't a node

- **Runtime state** (heartbeats, which window is attached) is disposable and never committed: state about nodes, not a node.
- **Generated views** draw nodes; they aren't nodes.
- **The sphere's own scaffolding** (the door file, `sphere.md`, the registries of layers and surface) is the frame the trees hang on.

## How it fits

- **Every tree** in the other chapters is this shape: [work](work.md), [knowledge](knowledge.md), [literacy](literacy.md), [focus](focus.md), [protocol](protocol.md), [agent trust](agent-trust.md).
- **[Focus](focus.md):** how a focus comes to hold a node, which is what makes it the one writer of its current state.
- **[Registries](registries.md):** indexes are generated from nodes; references use names, not paths.
- **[Projections](projections.md):** tree views and maps are drawn from nodes and their links.
