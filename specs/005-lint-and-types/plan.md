# Plan
- pyproject.toml: Ruff (E, F, W, I, B, UP; long lines allowed only in the prose content files and
  the HTML templates of build.py) and mypy.
- Annotate the content tables (projects, books, profile, business view) as dicts and lists of Any.
- Rename the ambiguous `l` in the preview page filter.
- Pinned ruff 0.17.6 and mypy 2.3.1 in a step before "Build".
