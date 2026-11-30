# Sphere

**Give your AI a persistent home.**

Stop starting every chat from scratch. Sphere gives your AI one place for everything you're working on, what you've decided, and how you think, so any conversation picks up where you left off. And it only learns something about you when you've said yes.

---

## Who it's for

- **You code with AI all day.** It knows your codebases, your conventions and the threads you have open, so a new session picks up mid-task instead of rediscovering your repo. → [Code](builds/code/)
- **You use AI at work, and keep re-explaining things.** Your projects, the people involved and what was decided stay put between chats, so you stop pasting the same background in. → [Base](builds/base/)
- **You want one command center for your life.** Every project in one place (the move, the taxes, the side project, the health goal) instead of a separate chat for each that forgets the others. → [Life](builds/life/)
- **You're learning with AI.** It keeps track of what you understand, explains at your level, and keeps the explanations worth keeping. → [Base](builds/base/)
- **You use ChatGPT or Claude in the browser, and suspect there's a better way.** There is: an AI that works from a folder that's yours, instead of a chat that forgets. [Get started](#get-started) shows the one new step.
- **You know second brains and life OSes.** This is a different take on one, built around your understanding rather than around automating you. See [a different take](#a-different-take-on-the-second-brain).

---

## What it looks like

Say Sherlock Holmes keeps his sphere at 221B. He opens a new window and asks *"where was I?"*:

```
Good morning, Holmes. The Baskerville case: you'd ruled out the
supernatural and were looking at who gains from the estate. Next: the
convict on the moor. Your monograph on tobacco ash is waiting on a final
read, and Watson's account of the case is due with his publisher Friday.
```

No re-explaining, and no hunting for the right chat. It knows who you are, everything you have on the go, how you like to work and what you decided last time, because all of it is in the folder.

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

```bash
git clone https://github.com/nonnullvoid/sphere.git ~/sphere-repo
~/sphere-repo/scripts/new-sphere base ~/sphere
cd ~/sphere && claude      # or open the folder in any AI tool that reads AGENTS.md
```

Then say hello. In about ten minutes it sets itself up with you: who you are, what you'd like help with, one principle you live by, and what's on your plate. After that, give each thing you're working on its own window, say *save* when you stop, and ask *"where was I?"* when you come back.

Or let your AI do it: open the cloned `sphere-repo` folder in your AI tool and ask it to set one up for you, or point it at [`assemble.md`](assemble.md). It asks what you'd like it for, picks a build with you, and tells you how to open it.

**You'll need** an AI tool that can read files and run commands in a folder, Python 3.9 or later for the sphere's scripts, and git for undo and history (recommended).

**Keeping it current:** after a `git pull` in `~/sphere-repo`, `~/sphere-repo/scripts/update-sphere ~/sphere` brings your sphere's tools up to date. It changes nothing you and your AI have written.

---

## Choosing a build

A build is a ready-made sphere for a kind of use. Pick one with `scripts/new-sphere <build> <folder>`; your sphere can grow its own way from there.

Each build also comes with a few **pages:** small dashboards your sphere opens in your browser, showing what's on the go, what's waiting on you and what you've finished. They're drawn from the same files, so they're always current.

| Build | For | What you get | Pages | How it talks |
|---|---|---|---|---|
| [**Base**](builds/base/) | Anyone; start here | All your projects in one place, plus what's true in your world, your ideas, what you're learning, and a record of wins | Today, Work | Plain, and names its parts when you want to know |
| [**Life**](builds/life/) | Running your whole life from one place | Base, plus life areas and habits, morning and weekly check-ins, and a place for what you come to value | Today, Work, Life | As Base |
| [**Code**](builds/code/) | Software engineering with AI | Base, plus a record of your codebases, a pull-request runbook, gates for agents doing code work, worktree lanes, meetings | Today, Work | Technical |
| [**Simple**](builds/simple/) | Someone who's never used a tool like this | Base, with plain words only, saving that just happens, and no permission prompts for its own tools | Home, My things | Plain words only |

Every build is assembled from [`common/`](common/): the same core, the same files, the same rules. [`builds/`](builds/) says how.

---

## A different take on the second brain

Sphere didn't start from second brains or life OSes. It started from one idea, a folder where your AI keeps what it needs to remember, and grew from there through daily use. Today its shape supports what second brains and life OSes are used for (your projects, what you know, your routines, a record of how you're growing), and just as well, coding with AI all day, or learning something new.

**You and your AI are the unit, working together in one place.** Not an assistant that studies you in the background and nudges you toward a goal, but a shared space where both of you work: the AI does the remembering and the legwork; you bring the judgment and stay the author. What it understands about you is written down with you, in your words. It proposes; you decide. It forecasts your day and never dictates it. It's built for the parts of life and work where *how you think* matters more than how much gets automated.

---

## What Sphere is not

- **Not an app.** No server, no account, no sync service. Files and a few small scripts.
- **Not a model, or the tool that runs one.** It works inside the AI tool you already use, and makes that AI oriented, not smarter.
- **Not automatic.** It proposes; you confirm. Its picture of you never changes behind your back.
- **Not finished.** The architecture is versioned because it will change. What's in it has held up in two spheres in daily use over six months; what hasn't been proven yet is marked as such.

**Probably not for you if** you mainly want an AI to run errands and automate your day. Agent platforms and automation-first life OSes do that very well.

---

## Going deeper

[ARCHITECTURE.md](ARCHITECTURE.md) is the overview: what's in a sphere and how it runs. [`spec/`](spec/) has a chapter per concern, from focus and work to how a sphere grows and how spheres share with each other. [BUILDING.md](BUILDING.md) is for making a build of your own.

Sphere began as a folder where an AI could keep what it needed to remember, and everything here grew from using it. It works with the open Agent Skills format, and any AI tool that reads `AGENTS.md`.

---

## License

MIT
