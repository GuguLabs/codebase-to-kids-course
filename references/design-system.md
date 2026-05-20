# Design System

The course should feel playful, clear, and calm. It should not look like a corporate dashboard.

## Visual principles

- Big readable text.
- Large tap targets.
- High contrast.
- Warm background.
- Clear “next thing to do.”
- Friendly icons and cards.
- No clutter.

## Suggested CSS variables

```css
:root {
  --bg: #fff8ee;
  --paper: #ffffff;
  --ink: #202020;
  --muted: #68615a;
  --line: #eadfce;
  --accent: #ff7a59;
  --accent-2: #2f9eaa;
  --accent-3: #f6c85f;
  --success: #2f9e44;
  --warning: #f59f00;
  --error: #e03131;

  --font-display: "Comic Neue", "Trebuchet MS", system-ui, sans-serif;
  --font-body: "Nunito", "Trebuchet MS", system-ui, sans-serif;
  --font-code: "JetBrains Mono", "Consolas", monospace;

  --radius: 20px;
  --shadow: 0 10px 30px rgba(67, 49, 32, 0.12);
}
```

## Layout

- Max width: 1100px.
- Each screen should fit on one laptop page when possible.
- Use cards, arrows, comics, badges, and timelines.
- Keep code blocks short and wrap long lines.

## Component suggestions

### Character card

Use for files, functions, classes, or components.

```html
<div class="character-card">
  <div class="avatar">🎮</div>
  <h3>Game Loop</h3>
  <p>The heartbeat that updates the game again and again.</p>
</div>
```

### Prediction box

```html
<div class="prediction-box">
  <h3>Before you run it</h3>
  <p>What do you think will happen if speed changes from 3 to 6?</p>
</div>
```

### Reflection card

```html
<div class="reflection-card">
  <strong>What did you notice?</strong>
  <p>Did the change affect one thing or many things?</p>
</div>
```
