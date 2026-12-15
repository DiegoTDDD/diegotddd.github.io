# Plan
Add a `rescue` job: `needs: next`, `if: always() && needs.next.result != 'success'`, which runs
`gh workflow run demos-awake.yml`. Jobs that depend on a failed job still run on a new runner
when their condition uses `always()`. The new run wakes the apps immediately and waits again.
