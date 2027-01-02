# Sphere

**Let AI grow beyond the chat. Shape it into your second self.**

Sphere is a structured space you share with AI: a folder on your computer that holds your work, your decisions and how you think. The more you shape it together, the better it fits you. And it only learns something about you when you've said yes.

Works with Claude Code, Codex or any AI tool that reads `AGENTS.md`. Open source, Apache 2.0.

**New here?** [See it in action](https://rutvijshah.com/content/sphere) · [Understand how it works](https://rutvijshah.com/content/sphere/concepts), one picture at a time · [Browse the Catalog](https://rutvijshah.com/content/sphere/catalog), every lens and frame it can come with

---

## Who it's for

- **You code with AI all day.** It knows your codebases, your conventions and the threads you have open, so a new session picks up mid-task instead of rediscovering your repo. → [Code Sphere](builds/code/)
- **You use AI at work, and keep re-explaining things.** Your projects, the people involved and what was decided stay put between chats, so you stop pasting the same background in. → [Base Sphere](builds/base/)
- **You want one command center for your life.** Every project in one place (the move, the taxes, the side project, the health goal) instead of a separate chat for each that forgets the others. → [Life Sphere](builds/life/)
- **You're learning with AI.** It keeps track of what you understand, explains at your level, and keeps the explanations worth keeping. → [Base Sphere](builds/base/)
- **You use ChatGPT or Claude in the browser, and suspect there's a better way.** There is: an AI that works from a folder that's yours, instead of a chat that forgets. [Get started](#get-started) shows the one new step.
- **You know second brains and life OSes.** This is a different take on one, built around your understanding rather than around automating you. See [a different take](#a-different-take-on-the-second-brain).

---

## What it looks like

You closed every chat last night. This morning you open a new one and ask *"where was I?"*:

```
Good morning. Three things were open last night.

The conference talk. You cut the history part because it ran long.
It still needs an ending.

The anniversary. A picnic by the lake, not a restaurant, because
that's where you met. Next: order the cake.

The balcony. Tomatoes over roses, for the morning sun. Next: pick
the pots.

The talk is on Thursday. Shall we find its ending?
```

No re-explaining, and no hunting for the right chat. It knows who you are, everything you have on the go, how you like to work and what you decided last time, because all of it is in the folder.

Give each thing you're working on its own window. When you stop, say *save*: the sphere writes down what happened, what was decided and what's next. A brand-new window, with no memory of the last one, picks up exactly where you left off, because the thread lives in the folder, not in the chat.

---

## What's inside

A folder, carefully structured: plain files, laid out so the AI knows where everything belongs and how to keep it current. Open it and read any of it.

| | |
|---|---|
| **`core/`** | Who you are, who the AI is, and the understanding and rules it works by. Read at the start of every conversation. |
| **`layers/`** | Work, what you know, ideas, what you're learning, wins. Opened when the work needs them. |
| **`surface/`** | Pages, drafts and whatever goes out. Always drawn from the layers, never the other way round. |

---

## Teach it once

Tell your sphere something true about how you work, once: *"Anything that goes out under my name, I want to see first."* It becomes part of what your sphere understands, written down with you.

Behavior follows from it: messages are drafted and shown to you before they go, nothing is sent without your yes, an agent working for you drafts but never sends, and every send leaves a receipt. Sharpen that understanding later, and the sphere re-checks everything built on it. Skills tell an AI what to do. This tells it why, and the why carries over to everything else.

---

## It asks before it learns

Your sphere notices things: a pattern you repeat, a correction you keep making. It doesn't quietly rewrite its picture of you. It asks: *"You've checked the thread before replying three times now. Want me to always do that?"* Say yes and you'll see exactly what changed; say no and nothing did.

It's all plain files on your computer, so you can open the folder and read every word it holds about you. Git keeps every change, and any save can be undone.

---

## Get started

**Sphere runs in an AI tool that can work with files on your computer,** such as [Claude Code](https://claude.com/claude-code) or Codex, rather than in a browser chat. If you've only used the chat apps, that's the one new step. The first conversation does the rest.

**Download a build** and unzip it: [Base Sphere](https://github.com/nonnullvoid/sphere/releases/latest/download/sphere-base.zip) · [Life Sphere](https://github.com/nonnullvoid/sphere/releases/latest/download/sphere-life.zip) · [Code Sphere](https://github.com/nonnullvoid/sphere/releases/latest/download/sphere-code.zip) · [Simple Sphere](https://github.com/nonnullvoid/sphere/releases/latest/download/sphere-simple.zip) ([which one?](#choosing-a-build)). You get a folder called `sphere`. Put it wherever you like, open it in your AI tool and say hello.

**Or make one from the repository:**

```bash
git clone https://github.com/nonnullvoid/sphere.git ~/sphere-repo
~/sphere-repo/scripts/new-sphere base ~/sphere
cd ~/sphere && claude      # or open the folder in any AI tool that reads AGENTS.md
```

Swap `base` for `life`, `code` or `simple`. Then say hello. In about ten minutes it sets itself up with you: who you are, what you'd like help with, one principle you live by, and what's on your plate.

Or let your AI do it: open the cloned `sphere-repo` folder in your AI tool and ask it to set one up for you, or point it at [`assemble.md`](assemble.md). It asks what you'd like it for, picks a build with you, and tells you how to open it.

**You'll need** an AI tool that can read files and run commands in a folder, Python 3.9 or later for the sphere's scripts, and git for undo and history (recommended).

**Keeping it current:** clone the repository if you downloaded a build, and after a `git pull` in `~/sphere-repo`, `~/sphere-repo/scripts/update-sphere ~/sphere` brings your sphere's tools up to date. It changes nothing you and your AI have written. For everything else that's new, each [release](https://github.com/nonnullvoid/sphere/releases) has a message to paste into your sphere, and it proposes the changes to you.

---

## Choosing a build

A build is a ready-made sphere for a kind of use. Pick one with `scripts/new-sphere <build> <folder>`; your sphere can grow its own way from there.

Each build also comes with a few **pages:** small dashboards your sphere opens in your browser, showing what's on the go, what's waiting on you and what you've finished. They're drawn from the same files, so they're always current, and they grow with the sphere: change what a page shows, or ask for a new one (a page for the move, a reading list, a client tracker) and the sphere builds it from what it already holds.

| Build | For | What you get | Pages | How it talks |
|---|---|---|---|---|
| [**Base Sphere**](builds/base/) | Anyone; start here | All your projects in one place, plus what's true in your world, your ideas, what you're learning, and a record of wins | Today, Work | Plain, and names its parts when you want to know |
| [**Life Sphere**](builds/life/) | Running your whole life from one place | Base Sphere, plus life areas and habits, morning and weekly check-ins, and a place for what you come to value | Today, Work, Life | As Base Sphere |
| [**Code Sphere**](builds/code/) | Software engineering with AI | Base Sphere, plus a record of your codebases, a pull-request runbook, gates for agents doing code work, worktree lanes, meetings | Today, Work | Technical |
| [**Simple Sphere**](builds/simple/) | Someone who's never used a tool like this | Base Sphere, with plain words only, saving that just happens, and no permission prompts for its own tools | Home, My things | Plain words only |

Every build is assembled from [`common/`](common/): the same core, the same files, the same rules. [`builds/`](builds/) says how.

---

## A different take on the second brain

Sphere didn't start from second brains or life OSes. It started from one idea, a folder where your AI keeps what it needs to remember, and grew from there through daily use. Today its shape supports what second brains and life OSes are used for (your projects, what you know, your routines, a record of how you're growing), and just as well, coding with AI all day, or learning something new.

**You and your AI are the unit, working together in one place.** Not an assistant that studies you in the background and nudges you toward a goal, but a shared space where both of you work: the AI does the remembering and the legwork; you bring the judgment and stay the author. What it understands about you is written down with you, in your words. It proposes; you decide. It forecasts your day and never dictates it. It's built for the parts of life and work where *how you think* matters more than how much gets automated.

---

## Spheres make spheres

A sphere keeps its shape (how it works: what it understands about working well, its routines, its pages) apart from its substance (your life). So the shape can travel: package it as a seed and start a new sphere from it, for a partner, a new job or a team. A seed is built from an allowlist and scanned for anything personal before it leaves. Your data stays home.

---

## What Sphere is not

- **Not an app.** No server, no account, no sync service. Files and a few small scripts.
- **Not a model, or the tool that runs one.** It works inside the AI tool you already use, and makes that AI oriented, not smarter.
- **Not automatic.** It proposes; you confirm. Its picture of you never changes behind your back.
- **Not finished.** The architecture is versioned because it will change. What's in it has held up in two spheres in daily use over six months.

**Probably not for you if** you mainly want an AI to run errands and automate your day. Agent platforms and automation-first life OSes do that very well.

---

## Going deeper

[The Catalog](docs/site/CATALOG.md) lists every lens and frame, one line each. [ARCHITECTURE.md](ARCHITECTURE.md) is the overview: what's in a sphere and how it runs. [`spec/`](spec/) has a chapter per concern, from focus and work to how a sphere grows and how spheres share with each other. [BUILDING.md](BUILDING.md) is for making a build of your own.

Sphere began as a folder where an AI could keep what it needed to remember, and everything here grew from using it. It works with the open Agent Skills format, and any AI tool that reads `AGENTS.md`.

---

## License

[Apache 2.0](LICENSE). Copies and adaptations keep the [NOTICE](NOTICE).
