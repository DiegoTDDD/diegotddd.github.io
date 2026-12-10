# Spec 002: A home page that reads at a glance

## Problem
- Featured showed each project's headline number with no caption: "0" for the warehouse meant
  nothing, and the fraud card said 83% while its text said "47% to 77%" (an older run).
- The 19 projects were a single long column of big numbers and paragraphs (7,700 px); the owner
  found the page messy.

## Requirements
- R1 Featured cards carry their own number and a short caption per language, chosen to read
  without context; their text matches the current results.
- R2 Projects become cards in a responsive grid (3 columns on a laptop, 1 on a phone): name,
  one line, then the measured result with its label, stack and links.
- R3 Filters, groups and links keep working.

## Acceptance
- Home page about 6,000 px on a laptop; link check passes; filters still hide and show cards.

## Update (owner's review)
- R4 No project leads with "0": the three that did (fraud detection, fraud streaming, cloud
  warehouse) lead with a positive measure, and the zero-loss proof moves into the caption.
- R5 The hero stat "17 with tests and checks in CI" read as a gap (19 projects; the 2 team
  projects have no public code) and states the basics; it becomes "9 live demos you can open".
