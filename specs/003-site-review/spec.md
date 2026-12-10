# Spec 003: Full review of the site for clutter and organization

## Findings and changes
- Case pages were one narrow 46rem column, leaving half the screen empty, and the measured
  results sat at the bottom. Now a two-column layout on wide screens: the story (view toggle,
  video or image, problem, solution, how it works, limits) on the left and a sticky panel on the
  right with the headline number, the results table, the stack, the links and the CI badge. On a
  phone the panel comes first. The manager view keeps the results visible.
- The results table repeated the headline as its first row (83% twice): rows with the headline's
  number are left out.
- The books page showed every cover twice (a shelf, then each book) and a "Book 1 of the
  trilogy" line under the subtitle that already says "Book One"; the language flag sat on every
  cover next to a "Written in English" label. The shelf, the line and the duplicate flags are gone
  from the books page; the home page keeps its shelf as the preview.
- The contact section repeated Email/WhatsApp/GitHub as buttons and as links; it keeps the links,
  now with GitHub.
- The skills list said "IAM e Workload Identity Federation" in English.
- On phones the theme button wrapped onto its own line; the header is one line now.

## Acceptance
- Link check passes on all pages; desktop and phone screenshots of the home, a case page and the
  books page.
