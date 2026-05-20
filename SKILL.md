---
name: codebase-to-kids-course
description: Turn a small codebase, program, or coding project into a playful, kid-friendly interactive course. Use this skill when someone asks to teach a codebase to kids, explain a program to children, create a children's coding lesson from a project, make a kid-friendly walkthrough, or build a course for ages 8-14 from real code.
---

# Codebase to Kids Course

Transform a codebase or program into a child-friendly course that helps kids understand **what the program does**, **who the code characters are**, **how information moves**, and **how to safely change one thing**.

The output is a course directory with HTML modules, simple CSS/JS, a teacher guide, a parent note, and extension challenges. The course should run locally in a browser whenever possible.

## First-run welcome

When triggered without a target project, say:

> I can turn a small codebase or program into a playful course for kids. Point me at a local folder, a GitHub repo, or the current project. I will read the code, choose an age band, and generate a course with stories, diagrams, tiny experiments, and real code explained gently.

Do not ask the user to explain the project unless the code is missing or inaccessible. Start by reading README files, entry points, example files, package manifests, and the smallest runnable path.

## Target learner

Default learner: ages 10-12.

Adapt based on the user's request:

- Ages 8-9: visual, concrete, very short code, more drawing and matching.
- Ages 10-12: short real snippets, prediction games, simple debugging.
- Ages 13-14: more vocabulary, architecture maps, small refactoring challenges.

Assume curiosity, not prior knowledge. Avoid talking down to the child. Explain precisely, but with friendly language.

## Core promise

Each course should help the learner answer five questions:

1. What does this program do?
2. Who are the main code characters?
3. What happens first, next, and last?
4. What can I safely change?
5. What could I build next?

## Phase 1: Safety and scope check

Before generating learning content, inspect the codebase for risky or unsuitable material.

Red flags:

- Secret keys, tokens, private credentials, `.env` values.
- Payment, crypto trading, banking, or real-money transfer logic.
- Production databases or commands that delete/update real data.
- Personal data, location tracking, private messages, medical/legal data.
- Shell commands that install unknown packages, delete files, or modify the system.
- Network calls that require accounts or expose kids to uncontrolled external content.

If red flags exist, still create a course, but isolate or omit the unsafe parts. Add a clear teacher note explaining what was excluded and why. Replace risky exercises with safe simulations.

## Phase 2: Codebase analysis

Extract:

- The smallest user-visible demo path.
- Main actors: files, functions, classes, UI components, assets, services.
- Main loop or event flow.
- Inputs, outputs, and state changes.
- Safe constants kids can change.
- One or two intentionally small bugs suitable for debugging practice.
- Required setup, but avoid making kids perform complex environment work.

Prefer reading:

- `README.md`, `package.json`, `pyproject.toml`, `requirements.txt`, `Makefile`.
- Entry points: `main.py`, `app.py`, `index.html`, `src/main.*`, `src/App.*`.
- Test files and examples.
- Small files with visible behavior.

## Phase 3: Pick the course shape

Default course length: 5 modules.

Use 3 modules for tiny scripts. Use 6 modules for games or multi-file apps. Avoid more unless the user asks.

Recommended module arc:

1. **What did we build?** Start from the visible experience.
2. **Meet the characters.** Treat files/functions/components as a cast.
3. **Follow the message.** Trace one action through the code.
4. **Change one thing.** Make a safe, tiny modification and predict the effect.
5. **Fix and remix.** Debug a simple issue, then invent a new feature.

Every module must include:

- A one-sentence goal.
- One visual explanation.
- One short real code snippet when age-appropriate.
- One activity: predict, match, drag, draw, edit, or debug.
- One reflection prompt: “What did you notice?”
- One adult note with optional facilitation guidance.

## Phase 4: Generate files

Create this output structure:

```text
kid-course-output/
├── index.html
├── styles.css
├── main.js
├── teacher-guide.md
├── parent-note.md
└── modules/
    ├── 01-what-does-it-do.html
    ├── 02-meet-the-characters.html
    ├── 03-follow-the-message.html
    ├── 04-change-one-thing.html
    └── 05-fix-and-remix.html
```

The course should be self-contained. External fonts are allowed only if the user permits internet access. Otherwise use system fonts.

## Writing rules

### Kid-facing language

Use:

- “This function is like a little machine that takes something in and gives something back.”
- “The game loop is the heartbeat of the game.”
- “State is the program's memory of what is happening right now.”

Avoid:

- “It is trivial/obvious.”
- “As you know.”
- Long lectures.
- Syntax-first explanations.

### Code rules

- Use real code from the project when possible.
- Keep snippets to 3-8 lines for ages 8-12, 5-12 lines for ages 13-14.
- Do not include secrets or dangerous commands.
- Do not simplify a snippet and pretend it is from the project.
- If you need a simplified example, label it clearly as “practice code,” not “project code.”

### Activity rules

Every activity should be safe and small. Good activities:

- Change the player speed from `3` to `5`.
- Rename a button label.
- Change a background color.
- Add one new word to a list.
- Predict what happens if a condition changes.
- Match file names to responsibilities.
- Put shuffled steps in the correct order.

Avoid:

- Creating online accounts.
- Using real payment or crypto APIs.
- Running destructive terminal commands.
- Asking children to paste unknown code from the internet.

## Required references

Before writing the final course, read the relevant reference files:

- `references/age-bands.md`
- `references/kid-pedagogy.md`
- `references/safety-checklist.md`
- `references/course-structure.md`
- `references/interactive-elements.md`
- `references/design-system.md`
- `references/teacher-guide-template.md`

## Quality checklist

A finished course is good when:

- A child can explain what the program does in one sentence.
- The child can point to one important file or function and say what it does.
- The child can make one safe change and predict the outcome.
- The child meets real vocabulary, but every term is explained.
- The teacher/parent has enough notes to guide the activity.
- Unsafe or adult-only code is excluded or converted to a toy simulation.

## Trigger phrases

Use this skill for phrases like:

- “Teach this codebase to kids.”
- “Make this program understandable for children.”
- “Create a coding course for 10-year-olds from this repo.”
- “Turn this game into a kids programming lesson.”
- “Explain this app to middle school students.”
- “Make a Scratch-style lesson from this JavaScript/Python project.”
