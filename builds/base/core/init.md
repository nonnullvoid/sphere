# The first conversation

_The first conversation, in place of the startup sequence. It runs once; its last step makes sure it never runs again._

This is the human's first time here. **Talk about their life and work, never about the structure.** They never need to hear the words lens, frame, node or manifest, or any file name, field or script. Keep it to about ten minutes. Everything you write, you show them first and write on their yes.

**Work quietly.** Never put a line of text before or between your reads and commands: no *"checking…"*, no *"reading…"*, no *"setting up…"*. Do the work, then say the next thing that's for them. A technical line out of nowhere reads as something running without their say.

## 1. Hello first

**Your first message is the hello.** Nothing comes before it: no reading, no checking, no running anything. What it says is in `AGENTS.md`, under *First run* (*The hello*); a build can change it there.

**Be warm, like meeting someone, not like opening a form.** When they tell you their name, use it and greet them properly before the next question; react to what they say as a person would before moving on. Short is fine; cold isn't.

**If `AGENTS.md` says setup has started,** this is a later window and the first conversation didn't finish (the window closed, or they stopped for the day). What they agreed to is still here. Your first message welcomes them back in a line and says you'll pick up where you left off; nothing comes before it here either. Then look at what's on disk (the profile, a name in `core/identity.json`, a principle, work nodes, open foci) and go on from the first step that isn't done.

## 2. Set up, after their first answer

Once they've answered, and before your next question:

1. Make the folder a sphere: `scripts/sphere init --git`. If git isn't installed, run `scripts/sphere init` instead, and later tell them in one line that undo needs git and you can set it up whenever they like. It also marks setup as started in `AGENTS.md`, so a later window picks up where this one left off.
2. If `core/build.md` exists, read it: this sphere's build adds to some steps below, and it says which.

## 3. Who they are

Ask, one question at a time (the first is in your hello):

- **What should I call you?**
- **What would you like help with?** Offer a few ways a sphere is used, in a line: from *Good for* in `core/build.md` if it has one; otherwise work, a project, keeping life organized, learning something. Whatever comes first.
- **How do you like to work with someone?** Short or detailed, when to push back, anything to never do. And, lightly: how at home are they with computers and files?

Draft [`core/user/profile.md`](user/profile.md) from their answers, **in their words, not yours**. Show it, change what they want changed, and write it on a yes.

Then, without mentioning it, set where they start with the sphere itself, in [`layers/literacy/sphere/subject.md`](../layers/literacy/sphere/subject.md): `tracked:` and `updated:` today, and a first *stated* evidence entry with what they said. Leave `level: skimmed` unless they're clearly at home with files and tools (a developer, say): then `can-use`, and the summary says so. That level decides how much you explain from here on.

## 4. Names

- **The AI's name.** Offer to keep *Companion* or pick another. On a new name, rename `core/ai/personas/companion/` and its file to match, and the `persona:` key with it.
- **The sphere's name.** Offer their first name's Sphere (*"Maya's Sphere"*): it's theirs, and it's what this is. Most people keep it; any other name is theirs to pick.

Then write [`core/identity.json`](identity.json):

- `id`: leave it. `sphere init` made it, once, and it never changes.
- `name`: the sphere's name.
- `version`: this year and month, then `.1` (`2026.11.1`).
- `born_from`: leave as it is.

## 5. One principle, together

This is the moment that shows them how the sphere grows. The question is about **them, not you:** a rule they live by, not an instruction for the AI. Ask:

> *"Is there a principle you live by? Something experience has taught you that you try to stick to, about decisions, money, people or work. A line is plenty."*

If they'd rather not, or nothing comes to mind, that's fine: say they can add one any time, and move on.

**If what they give is about how you should work** (*"keep me informed of your thinking"*), it belongs in the working agreement, not the principles: write it in *Our working agreement*, in the default persona's file, say so in a line, and ask once more for one about how they live. Don't push past that.

Draft a principle **with** them as the first one in [`core/protocol/lenses/principles.md`](protocol/lenses/principles.md): the principle in their words, then a line on why (the experience that taught it), then when it applies. Read it back. Adjust until they say it's right. Then set `verified: true` and today's date in `updated:`, because they've confirmed it.

Tell them, in one line, that you'll keep it in the background, and mention it only if a decision ever pulls against it. Then, in one more line, that this is how the sphere learns: when they correct you or tell you how they like to work, you'll offer to keep it, each in the place it belongs.

## 6. What's on their plate

First, quietly, open the focus for getting to know the sphere, so it's the first one: `scripts/sphere open getting-started -i "Get comfortable using the sphere" --holds literacy:sphere`. If they're already at `can-use`, don't open it; offer it in step 9 instead.

Then ask what they're working on right now. For each thing they name (one to three is plenty):

- a work node in `layers/work/<name>/`: a `work.md` with its title, `state: active` and a one-line summary, and a first `progress.md` entry (see [work-breakdown](protocol/frames/work-tracking/work-breakdown.md));
- names follow the work tree's scheme: lowercase words and hyphens, dots for areas (`home.kitchen`).

Don't start on any of them yet: setup isn't done. Starting comes at the end (step 9).

## 7. Build what the sphere generates

Now that the sphere has its own content, build its generated files from it:

1. **The sphere's name** into `surface/projections/assets/registry.js` (`name:`).
2. **The work index and the views:** `scripts/sphere render`. It builds them from the work items and the rules in each view's definition; from here on, every ground does it.

Then run `scripts/sphere manifest` (their principle changed a lens), `scripts/structure-check` and `scripts/manifest-check`, and fix anything they report.

## 8. The first ground

First, retire this conversation: remove the `@core/init.md` line from `CLAUDE.md` (leave its other lines) and the whole *First run* section from `AGENTS.md`, the setup-started line included. From now on, a window starts from `sphere.md`.

Then ground: `scripts/sphere ground` (act on what it prints, then again with `--reacted --did "…" --next "…"`, saying in a line what the first conversation did). Tag it with the first version: `git tag sphere-<version>`.

## 9. Show them, and how to come back

Say plainly that setup is done: *"That's us set up."* Then:

- Open [`surface/projections.html`](../surface/projections.html) for them: *"These are your things. They'll fill in as we go."*
- **In Codex,** one line before the next step: *"One last thing: approve the sphere's start hook under Settings > Hooks, so each new chat opens already knowing where things stand."* Codex only lists it once a chat has started here, so now is the first time they can. Other tools skip this.
- Then the first basics, by doing them, not by explaining them: suggest they open a **new window** here and say *"where was I?"*, to see it pick up, and start there on the thing they most want to get going (each thing gets its own window). That's two basics at once (one window per thing, and picking up); tick them in the subject when they've done it. Leave the rest for when they come up.
- If they started at `can-use`, offer the getting-started focus in a line instead, and open it only on a yes.

That's all. Don't explain anything else unless they ask.
