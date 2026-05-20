#!/usr/bin/env python3
"""Create a starter folder for a kid-friendly codebase course.

This helper does not analyze code. It only creates a clean output structure
that a Claude Code skill or human teacher can fill in.
"""

from __future__ import annotations

import argparse
from pathlib import Path

DEFAULT_MODULES = [
    "what-does-it-do",
    "meet-the-characters",
    "follow-the-message",
    "change-one-thing",
    "fix-and-remix",
]


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description="Scaffold a kids code course folder.")
    parser.add_argument("output", nargs="?", default="kid-course-output")
    parser.add_argument("--title", default="My Code Adventure")
    args = parser.parse_args()

    root = Path(args.output)
    modules_dir = root / "modules"
    modules_dir.mkdir(parents=True, exist_ok=True)

    write(
        root / "index.html",
        f"""<!doctype html>
<html lang=\"en\">
<head>
  <meta charset=\"utf-8\" />
  <meta name=\"viewport\" content=\"width=device-width, initial-scale=1\" />
  <title>{args.title}</title>
  <link rel=\"stylesheet\" href=\"styles.css\" />
</head>
<body>
  <main>
    <h1>{args.title}</h1>
    <p>Replace this page with assembled modules.</p>
  </main>
  <script src=\"main.js\"></script>
</body>
</html>
""",
    )

    write(
        root / "styles.css",
        """:root { --bg:#fff8ee; --ink:#202020; --accent:#ff7a59; }
body { margin:0; font-family: system-ui, sans-serif; background:var(--bg); color:var(--ink); }
main { max-width: 960px; margin: 0 auto; padding: 40px 20px; }
.module, .card { background:#fff; border-radius:20px; padding:24px; box-shadow:0 10px 30px rgba(67,49,32,.12); }
code, pre { white-space: pre-wrap; }
""",
    )

    write(
        root / "main.js",
        """document.querySelectorAll('[data-reveal]').forEach((button) => {
  button.addEventListener('click', () => {
    const target = document.querySelector(button.dataset.reveal);
    if (target) target.hidden = !target.hidden;
  });
});
""",
    )

    for i, slug in enumerate(DEFAULT_MODULES, start=1):
        title = slug.replace("-", " ").title()
        write(
            modules_dir / f"{i:02d}-{slug}.html",
            f"""<section class=\"module\" id=\"module-{i}\">
  <h2>{title}</h2>
  <p class=\"goal\">Goal: TODO</p>
  <div class=\"card\">TODO: visual, code comic, or activity</div>
</section>
""",
        )

    write(root / "teacher-guide.md", f"# Teacher Guide: {args.title}\n\nTODO\n")
    write(root / "parent-note.md", f"# Parent Note: {args.title}\n\nTODO\n")

    print(f"Created {root}")


if __name__ == "__main__":
    main()
