# Interactive Elements

Use at least one interactive element per module. Keep interactions simple enough for kids to understand without instructions from an adult.

## 1. Code as a comic

Purpose: connect real code to meaning.

```html
<div class="code-comic">
  <pre><code>score = score + 1
player.x = player.x + speed</code></pre>
  <div class="comic-lines">
    <p>🏆 Add one point to the score.</p>
    <p>🏃 Move the player to the right by the speed amount.</p>
  </div>
</div>
```

Rules:

- Use real code unless labeled “practice code.”
- Keep it short.
- Explain what each meaningful line does.

## 2. Predict-change-observe

Purpose: help kids reason before running.

```html
<div class="experiment-card" data-kind="predict-change-observe">
  <h3>Try it: make the player faster</h3>
  <ol>
    <li>Find <code>speed = 3</code>.</li>
    <li>Predict what happens if it becomes <code>speed = 6</code>.</li>
    <li>Run the program and compare.</li>
  </ol>
</div>
```

## 3. Match the character

Purpose: teach file/function responsibilities.

```html
<div class="match-game">
  <div class="match-item">main.py</div>
  <div class="match-target">Starts the program</div>
</div>
```

## 4. Step sorter

Purpose: trace events.

```html
<div class="step-sorter">
  <p>Put these in order:</p>
  <button>Screen redraws</button>
  <button>Player clicks button</button>
  <button>Score changes</button>
</div>
```

Correct order should be provided in `data-answer` when JS is available.

## 5. Debug detective

Purpose: normalize bugs as clues.

```html
<div class="debug-detective">
  <h3>Bug clue</h3>
  <p>The score goes down when you win. Which line might be suspicious?</p>
</div>
```

## 6. Remix challenge

Purpose: creative extension.

```html
<div class="remix-challenge">
  <h3>Your remix</h3>
  <p>Add one new enemy, color, message, sound, or rule.</p>
</div>
```

## 7. Vocabulary pop cards

Purpose: introduce real terms gently.

```html
<span class="vocab" data-definition="A function is a reusable set of instructions.">function</span>
```

Vocabulary should be defined on first use in each module.
