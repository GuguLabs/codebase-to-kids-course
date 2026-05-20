# Codebase to Kids Course

Turn any small codebase or program into a playful, kid-friendly, interactive learning course.

This repository is designed as a **Claude Code skill**. It helps an AI coding assistant read a project, understand how it works, and generate a course that teaches children through stories, puzzles, drawings, mini-challenges, and real code snippets.

## Who it is for

- Kids ages 8–14 who are curious about how games, websites, robots, chatbots, or apps work.
- Parents, teachers, mentors, and coding clubs who want to teach from real projects instead of abstract syntax drills.
- Builders who want to turn their own projects into learning material for children.

## What it creates

The skill generates a folder containing an offline course:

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
    └── 05-build-your-own-twist.html
```

Each course includes:

- A story-based explanation of what the program does.
- “Code as a comic” blocks: real code on one side, kid-friendly meaning on the other.
- Tiny experiments kids can run safely.
- Debugging games such as “find the silly mistake.”
- Creative extension challenges.
- Teacher/parent facilitation notes.

## Design philosophy

### Real code, gentle entry

Children should see real code, but not be buried under it. Each code block should be short, honest, and connected to something they can see or do.

### Change one thing

Every module should include a tiny safe edit: change a color, score, speed, word, rule, message, or picture. Kids learn fastest when they can predict, edit, and observe.

### Characters before architecture

Instead of starting with “frontend,” “backend,” or “API,” introduce the project as a cast of characters: the button, the game loop, the scorekeeper, the messenger, the storage box.

### Safety first

Avoid secret keys, payment code, production databases, personal data, destructive shell commands, and unsafe internet behavior. Courses should use sandboxed examples and local-only activities unless an adult intentionally configures otherwise.

## How to use as a Claude Code skill

1. Copy this folder into your Claude Code skills directory:

```bash
mkdir -p ~/.claude/skills
cp -R codebase-to-kids-course ~/.claude/skills/
```

2. Open a project in Claude Code.
3. Say one of these:

```text
Turn this program into a kids course.
Make this codebase teachable for 10-year-olds.
Create a kid-friendly course from this game.
Explain this app to middle school students.
```

## Recommended project types

Best fits:

- Small browser games.
- Python scripts.
- Scratch-like JavaScript projects.
- Turtle graphics.
- Simple websites.
- Toy chatbots.
- Arduino or micro:bit examples.
- Data visualizations for kids.

Use extra care with:

- Authentication systems.
- Crypto/payment code.
- Production backends.
- Personal-data apps.
- Anything involving external accounts or real money.

## Repository structure

```text
codebase-to-kids-course/
├── SKILL.md
├── README.md
├── references/
│   ├── age-bands.md
│   ├── course-structure.md
│   ├── design-system.md
│   ├── interactive-elements.md
│   ├── kid-pedagogy.md
│   ├── safety-checklist.md
│   └── teacher-guide-template.md
├── examples/
│   ├── sample-course-outline.md
│   └── sample-module.html
└── tools/
    └── scaffold_kids_course.py
```
## Credits

Created by [Gugulabs](https://github.com/GuguLabs) with Codex.

Inspired by [@zarazhangrui](https://github.com/zarazhangrui).

## License

MIT. See `LICENSE`.
