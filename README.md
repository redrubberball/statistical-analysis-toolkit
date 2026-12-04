# Statistical Analysis Toolkit — V2.3 student pilot

## Update the existing GitHub Pages site
Extract this ZIP. Upload all six website files from the ZIP to the root of your existing `statistical-analysis-toolkit` repository, replacing the existing files: `index.html`, `app.js`, `stats.js`, `samples.js`, `style.css`, `jszip.min.js`. README and validation notes are optional. Commit to `main`. Keep the existing Pages configuration (main branch, root). Open https://redrubberball.github.io/statistical-analysis-toolkit/ and hard-refresh (Ctrl+F5 on Windows). The footer should read V2.3 pilot. Nothing is published by downloading this ZIP.

## Student workflow
Upload Excel or CSV, review Quick Overview / missing data / variable types, select an analysis, choose variables and press Create Analysis, Calculate Confidence Interval, or Run Hypothesis Test. Essential results and data used are visible; supporting details and optional features are collapsed. Changed statistical inputs invalidate the prior result and its exports. PNG export is automatic, white background, and up to 3x resolution (limited for very large images). Interpretation help is guidance, not a generated conclusion.

## Sample data and credits
- Orange Blossom College Bike Share Pilot: fictional instructor-supplied teaching dataset (96 observations).
- Iris (150 observations): Fisher, R. A. (1936), Iris, UCI Machine Learning Repository, https://archive.ics.uci.edu/dataset/53/iris, CC BY 4.0 https://creativecommons.org/licenses/by/4.0/. Repackaged from scikit-learn, with species names and column names formatted for teaching.
- Palmer Penguins (344 observations): Horst, A. M., Hill, A. P., & Gorman, K. B. (2020), palmerpenguins, https://allisonhorst.github.io/palmerpenguins/, CC0. Repackaged from the plotnine teaching dataset as CSV with missing values blank.
- Titanic — Teaching Dataset (891 records): converted from the instructor-provided Titanic_Teaching_Dataset.xlsx, including its cached derived columns. Original source per workbook: https://www.kaggle.com/competitions/titanic/data. Confirm redistribution permissions for the exact teaching copy before public distribution. Ames Housing remains a source-download/import option (https://www.openintro.org/data/index.php?data=ames); the CSV could not be retrieved in this environment. No private group datasets are bundled.

## Validation and limits
This is a student pilot, not an exhaustively certified statistical package. See VALIDATION.md. Conventional textbook inference methods require researcher assessment of assumptions. Beta tools are not fully checked. Review variable types (numeric codes may represent qualitative variables). Blank cells are missing; nonblank missing codes require review. Excel support covers ordinary XLSX worksheets and cached values, not legacy XLS, formula recalculation or automatic date serial conversion. For time data, use ISO dates or four-digit years; time series remains Beta. Data stays in browser memory, and is not uploaded or saved automatically. Do not commit student data to a public repository.

Test the actual hosted site, Canvas iframe and student browser clipboard/downloads before distributing the link. Copy may be restricted by browser permissions; use Download PNG. Advanced customization and dataset documentation are basic; derived variables, saved sessions, full worksheet exports, and all proposed advanced graph features are not complete.

## Canvas
Use the existing public URL. For an optional embed:
```html
<iframe title="Statistical Analysis Toolkit" src="https://redrubberball.github.io/statistical-analysis-toolkit/" width="100%" height="1000" style="border:0;" allow="clipboard-write" loading="lazy"></iframe>
<p><a href="https://redrubberball.github.io/statistical-analysis-toolkit/" target="_blank" rel="noopener">Open the full toolkit in a new tab</a></p>
```

## V2.3 update
Searchable top tool menu and direct graph shortcuts, graph-specific setup controls, explicit Apply Changes for customization, table row/column selection, independent scatterplot annotations, visible outlier summaries, compact success-definition snapshot, grouping warnings, combined evidence/decision screen, clickable optional conclusion guidance, and confidence interval interpretation guidance. See VALIDATION.md for scope and limitations. The live website is unchanged until you upload the files.

## V2.4 pilot update
Upload all root website files and the `workspace/` folder (containing `index.html`) to the existing repository. Keep the existing Pages configuration. Quick Analysis remains at the root; Research Workspace is at `workspace/`. Hard refresh after deployment.

New: dataset recoding (including category labels), numerical ranges, arithmetic variables, row filters, missing-code replacement, derived-variable deletion, undo/restore, CSV export; standalone summary statistics with up to two grouping variables; correlation interpretation reference and checks; compact vector Stat Toolkit watermark; workspace variable profiles, saved analysis snapshots and downloadable JSON sessions. The existing rename/type and documentation controls remain. Transfers use temporary same-tab session storage, subject to browser quota and restrictions. Session files contain data; do not publish them. Saved analyses are snapshots, not editable live analyses. Existing statistical engine unchanged.

Pilot limitations: visual interpretation examples and checks for all analysis types, richer data dictionary, decision guide, combined appendix exports, multi-variable summary selection and editing derived formulas are not complete. Test hosted navigation, clipboard and PNG exports before student use.
