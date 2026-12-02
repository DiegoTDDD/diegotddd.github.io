# Spec 001: Keep every linked Streamlit demo awake without depending on Claude

## Problem
Streamlit Community Cloud puts an app to sleep after 12 hours without a visit. Each app repo
has an "App health" workflow that wakes it, but GitHub's schedule fired it a few times a day at
best (zero times in 10 hours on an hourly cron, 2026-12-01). Visitors met the sleep screen.

## Requirements
- R1 One workflow in this repository opens all 8 linked demos in a real browser and wakes them.
- R2 It keeps itself going: a "next" job waits 5.5 hours and starts the workflow again with the
  repository token (workflow_dispatch is the one event that token may start). No personal token,
  account or outside scheduler (an earlier draft used cron-job.org; dropped so nothing needs the
  owner's credentials).
- R3 GitHub's schedule (every 3 hours) stays as a backup.
- R4 A demo that stays asleep or shows an error fails its matrix job (the owner gets the e-mail).
- R5 No paid service, no Claude session in the loop.

## Acceptance
- A manual dispatch wakes all 8 demos.
- Runs follow each other about every 5.5 hours, with one run going and at most one waiting.
