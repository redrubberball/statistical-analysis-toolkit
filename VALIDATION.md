# V2 validation record

- Node syntax check: passed.
- Existing numerical regression suite: 30 inference cases, 169 numerical comparisons with SciPy, passed.
- Chromium in-memory browser smoke test using actual Heart Disease XLSX: 303 rows, 14 variables, two blank-containing variables; overview, empty initial results, explicit compute, stale result invalidation, qualitative success checkboxes and preview, dataset chooser cancellation, category navigation, PNG blob generation, three bundled sample imports.
- Browser smoke tests generated outputs for qualitative distribution, quantitative distribution, comparative quantitative, qualitative comparison, scatterplot, grouped scatterplot, all five confidence interval methods, and all seven hypothesis test methods. No JavaScript page errors during those tests. These checks establish basic execution, not complete numerical validation of every graph or workflow.
- Browser navigation to local files was restricted by the execution environment, so the browser test injected the actual source into an in-memory page. Actual GitHub Pages hosting, Canvas embedding, clipboard, downloaded-file saving, ZIP download, mobile layout, time series, alternative graph options and comprehensive edge cases remain unverified. Do not describe these as fully checked.
- Dataset preview and overview tested with instructor-provided Heart Disease workbook privately; this workbook is not included in the public release.
