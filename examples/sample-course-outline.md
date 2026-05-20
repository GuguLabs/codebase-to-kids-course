# Sample Course Outline: Tiny Jump Game

Target age: 10-12

## Module 1: What did we build?

Goal: Understand the game from the player's view.

Visual: Screenshot with labels: player, ground, obstacle, score.

Activity: Predict what happens when the player presses space.

Vocabulary: program, input, output.

## Module 2: Meet the characters

Goal: Identify the main code characters.

Characters:

- `player`: the jumper.
- `obstacles`: things to dodge.
- `score`: the scoreboard.
- `gameLoop()`: the heartbeat.
- `draw()`: the artist.

Activity: Match each character to its job.

Vocabulary: variable, function, list.

## Module 3: Follow the jump message

Goal: Trace a key press through the code.

Flow:

```text
space key -> key listener -> jump() -> velocity changes -> gameLoop updates position -> draw shows jump
```

Activity: Put shuffled steps in order.

Vocabulary: event, state, loop.

## Module 4: Change one thing

Goal: Make a safe code edit.

Change:

```js
const gravity = 0.8;
```

to:

```js
const gravity = 0.5;
```

Activity: Predict whether the player falls faster or slower.

Vocabulary: constant, value.

## Module 5: Fix and remix

Goal: Debug one bug and invent one feature.

Debug clue: The score keeps increasing after the game is over.

Remix challenge: Add a “super jump” power-up.

Vocabulary: bug, condition.
