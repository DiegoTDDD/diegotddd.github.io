# 006: Every number on the site matches its source

## Problem

A line-by-line review found figures that had drifted from the repositories they describe, and three
behaviour bugs:

- Test counts behind the latest CI runs: sec-mcp-agent 72 (site said 71), realtime-fraud-streaming 60
  (47), nyc-taxi tip model 46 (42).
- realtime-fraud-detection-ml now has a real-data benchmark (ULB card transactions, PR-AUC 0.78,
  76% recall at 89% precision). The fraud calculator and the manager view still used the synthetic
  96.6% / 96.6%.
- llm-from-scratch KV-cache speed-up is 4.70x to 9.19x across five runs (site said 4.97x and 5.8x).
- The llm-evals headline "0.705 ± 0.15" was a configured baseline, not a measurement.
- olist-cloud: "80%+" fewer bytes; the measured value is 83% for one month and 92% for the full history.
- Economic snapshot is refreshed weekly, not monthly. olist AI agent is 72% in the latest run.
- sec-filings-rag hybrid recall is 78% vs 40% dense (site said 80% vs 43%).
- "66 files became 16" and "4,597 / 4,597" quote one CI run; the counts change every run.
- The books stat was a hard-coded 5.
- The 404 page ran the language redirect, so a visitor whose browser is not Portuguese was sent to the
  English home without seeing that the address was wrong.
- JSON-LD `alumniOf` held plain strings instead of organizations.
- Returning to the tab restarted videos the visitor had paused.
- At 320 to 375 px the Portuguese header overflowed the screen by up to 57 px.

## Tasks

- [x] T1 Update every figure above in projects.py, projects_pt.py, content.py, business.py and build.py
      (PT and EN in step).
- [x] T2 Books stat from `len(BOOKS)`; no redirect on 404; `EducationalOrganization` objects.
- [x] T3 site.js remembers a pause made while the page is visible and leaves that video alone.
- [x] T4 Header nav wraps on phones.
- [x] T5 Checks: ruff, mypy, build, link check on 44 pages, no horizontal overflow on any page at
      320/360/375/1440 px, pause test in Chromium.

## Second pass (independent review)

- [x] T6 sec-filings-rag: dense hit@5 0.42, hybrid recall@20 0.97, 66 questions = 6 hand-written + 60
      generated (retrieval measured on the 60).
- [x] T7 olist-cloud: 83% / 92% and the rating curve are labelled as the pre-replay full-history snapshot.
- [x] T8 llm-from-scratch corpus 13.3M characters, 11.9M for training. Guardrails layers as in ADR 0002
      (input, data, tool policy, output, critic, logs). Freight demo wakes in about 30 s.
- [x] T9 Figures from weekly or monthly jobs are anchored to a named run or decision date, never "latest".
- [x] T10 Team projects are "used by real teams" (one was a six-month pilot); the projects stat counts
      only projects with measured results; project cards are h4 under their group's h3.
- [x] T11 Fraud investigation agents from eval runs 5 and 6 on 150 cases: graph 79% (72% to 85%)
      ties the rules case for case and beats a single call (43%, p < 0.001); the 30-to-150 story
      and the cost per case are stated, in the project page, the featured card and the manager view.
