# V2.3 validation — December 2, 2026

## Checks executed on this package
- JavaScript syntax: app.js passes Node syntax check.
- Statistical regression suite: 30 inference cases and 169 numerical comparisons against SciPy passed.
- Chromium smoke tests: all seven hypothesis test methods and five confidence interval methods executed using Palmer Penguins. No page errors in these tests.
- Searchable top navigation, direct boxplot shortcut, dataset handoff, irrelevant bin control hidden and default outlier summary visible.
- Scatterplot: correlation annotation present before Apply Changes; after applying independent display settings, r hidden and equation visible. Grouped r values displayed (Adelie 0.468, Chinstrap 0.642, Gentoo 0.703).
- Table customization cancel path exercised.
- Hypothesis reveal is independent of claim-location checking. Critical-value evidence view displays nonrejection-region label. Conclusion helper accepts selected cell and provides feedback after Check.
- Each CI method shows optional interpretation guidance.
- Titanic teaching dataset loads 891 observations.

## Limitations and release checks
This is a tested pilot, not exhaustive validation. Numerical engine is unchanged. Browser tests exercise representative workflows, not every possible interaction. Full responsive/mobile, actual GitHub Pages, Canvas iframe, clipboard, all PNG/ZIP exports and direct URLs have not been retested in this revision. Table row selection is implemented but not exhaustively checked across outputs. Customization is still basic: full gradients, axis bounds/tick controls, all pie and grouped styling choices, preserving every style across regenerations, and complete combined report presets are unfinished. Reset defaults currently applies immediately; ordinary customization uses Apply Changes. Numerical condition details are still primarily displayed with results; not every method has a pre-calculation automatic preview or full manual checklist. The setup snapshot is not universal. Warnings are basic. Review/export uses existing component exports and optional ZIP rather than a fully redesigned combined report builder. Some advanced tools remain Beta. No deployment performed.

Titanic is the instructor-provided teaching workbook; original source attributed to Kaggle Titanic training data. Confirm public redistribution permission before committing it. Ames Housing remains source-download/import only: the actual course CSV was unavailable and external retrieval previously failed. No private student group data is bundled. 

V2.4: JavaScript syntax checked; existing verification script passed 30 inference cases / 169 numerical comparisons. Chromium DOM smoke test (scripts injected into local page): recode 0 vs 1–4 with missing preserved; grouped mean 350.00; compact SVG dimensions; no page errors during these checks. Direct browser navigation was blocked by environment policy, so hosted workspace transfer, clipboard and PNG downloads were not verified. Full regression testing remains necessary.
