# Spec 004: the demos-awake loop survives a lost runner

## Problem
On 2026-12-14 the `next` job of run 12:42 UTC died after 2h45m of its 5.5 h wait, with no log
(the hosted runner was lost). It never started the next run, so the loop stopped until the
backup cron fired at 02:41 UTC the next day, about 14 hours after the last wake. Streamlit
sleeps an app after 12 hours without a visit.

## Requirement
If `next` ends in anything but success (failure, cancellation, lost runner, timeout), a new
run starts at once from a fresh runner, so the chain never breaks.
