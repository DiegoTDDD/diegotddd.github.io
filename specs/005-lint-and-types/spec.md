# Spec 005: lint and type check the site generator

## Problem
The Pages workflow built and link-checked the site but never linted or type-checked the Python
that generates it. The content tables were untyped, so mypy saw each project as `object`.

## Requirement
Ruff and mypy (with `check_untyped_defs`) run before the build and fail the deploy on any error.
