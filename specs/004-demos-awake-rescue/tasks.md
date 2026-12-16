# Tasks
- [x] T1 Add the rescue job to .github/workflows/demos-awake.yml
- [x] T2 Valid YAML, jobs wake, next, rescue
- [x] T3 When `next` fails, a rescue-started run follows within minutes (tested 16 Dec: run 49680556627 failed `next` on purpose, rescue started 49680951926 three minutes later)
- [x] T4 Re-enable the workflow from inside it every run, so the 60-day inactivity rule never disables it
- [x] T5 `simulate_next_failure` dispatch input makes `next` fail at once, so the rescue can be tested on demand (cancelling a run cannot: `next` has `if: always()` and keeps running)
