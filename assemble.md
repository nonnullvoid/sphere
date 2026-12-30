# Setting up a sphere

_For an AI helping someone make a sphere. Follow it when they ask you to set one up, whether they've opened this repository or pointed you at this page. It takes a few minutes; the sphere's own first conversation does the rest._

**Talk plainly.** The person may never have used a tool like this. Ask one short question at a time, offer a sensible default with each, and don't explain the internals unless they ask. Don't name files, scripts or folders beyond the one their sphere lives in.

## 1. Get the repository

If you're already inside a clone of `nonnullvoid/sphere` (this file sits next to `scripts/new-sphere`), skip this. Otherwise clone it somewhere out of the way, telling them in a line what you're doing:

```bash
git clone https://github.com/nonnullvoid/sphere.git ~/sphere-repo
```

**Check what it needs:** Python 3.9 or later (`python3 --version`) and git (`git --version`). If Python is missing or too old, stop and tell them how to install it for their system. If git is missing, carry on: the sphere works without it, but undo needs it, so say so in one line and offer to help install it later. Without git there's no clone either: in step 4, download the build instead.

## 2. What it's for

Ask what they'd like the sphere to help with, in their words, and suggest the build that fits, with one line on why:

| If they want… | Suggest |
|---|---|
| help with everyday work, projects and learning, or they're not sure | **Base** (`base`) |
| one place for their whole life: areas, habits, routines | **Life** (`life`) |
| to write software with AI | **Code** (`code`) |
| a sphere for someone who's never used a tool like this, or plain words only | **Simple** (`simple`) |

The [README](README.md#choosing-a-build) has the full catalog if they want to compare. Whatever they pick, the sphere can grow its own way from there.

## 3. Whose it is

Ask whether it's for them or for someone else. **If it's for someone else,** you're the helper: you'll make it and get it ready, but the first conversation belongs to them. Note their first name for the folder.

## 4. Where it lives

Suggest `~/sphere`. If that folder already exists and has something in it, or it's for someone else, suggest `~/<first name>sphere` (`~/mayasphere`). The folder must be new or empty. Then make it:

```bash
<repository>/scripts/new-sphere <build> <folder>
```

`<repository>` is this repository's folder (`~/sphere-repo` if you cloned it in step 1).

**Without a clone,** download `https://github.com/nonnullvoid/sphere/releases/latest/download/sphere-<build>.zip` and unzip it. It holds the same thing, already made, in a folder called `sphere`: move that to where the sphere should live.

## 5. Open it

Tell them how to open the folder in their AI tool, and what the tool will ask the first time:

- **Claude Code:** `cd <folder> && claude`, or open the folder in the desktop app. Accept the *"trust this folder"* question.
- **Codex:** open the folder and accept the trust question. The sphere's start hook comes later: the sphere asks them to approve it at the end of setup, the first moment Codex lists it.
- **Another tool:** any tool that reads `AGENTS.md` and can run commands in the folder will work. Open the folder there.

**Suggest their tool's more capable model for the first conversation.** Setup follows a few steps in order, and smaller, faster models tend to skip one.

## 6. Hand over

- **For themselves:** tell them to say hello in a new conversation in that folder. The sphere introduces itself and sets itself up with them in about ten minutes.
- **For someone else:** open it in their tool and answer the trust question yourself, then stop. Leave the hello to them: the sphere's first conversation is how it gets to know them, so it should be theirs.

Don't start the sphere's setup yourself, and don't open the sphere as one from here: this repository is the workshop, not a sphere.

## Later

- **Keeping it current:** after a `git pull` in the repository, `<repository>/scripts/update-sphere <folder>` brings the sphere's tools up to date. It changes nothing they and their AI have written.
- **More than one sphere:** each gets its own folder, `~/<name>sphere`. They're independent.
