# Statistical Analysis Toolkit — V2.1 student pilot

## Update the existing GitHub Pages site
Extract this ZIP. Upload all six website files from the ZIP to the root of your existing `statistical-analysis-toolkit` repository, replacing the existing files: `index.html`, `app.js`, `stats.js`, `samples.js`, `style.css`, `jszip.min.js`. README and validation notes are optional. Commit to `main`. Keep the existing Pages configuration (main branch, root). Open https://redrubberball.github.io/statistical-analysis-toolkit/ and hard-refresh (Ctrl+F5 on Windows). The footer should read V2.1 pilot. Nothing is published by downloading this ZIP.

## Student workflow
Upload Excel or CSV, review Quick Overview / missing data / variable types, select an analysis, choose variables and press Create Analysis, Calculate Confidence Interval, or Run Hypothesis Test. Essential results and data used are visible; supporting details and optional features are collapsed. Changed statistical inputs invalidate the prior result and its exports. PNG export is automatic, white background, and up to 3x resolution (limited for very large images). Interpretation help is guidance, not a generated conclusion.

## Sample data and credits
- Orange Blossom College Bike Share Pilot: fictional instructor-supplied teaching dataset (96 observations).
- Iris (150 observations): Fisher, R. A. (1936), Iris, UCI Machine Learning Repository, https://archive.ics.uci.edu/dataset/53/iris, CC BY 4.0 https://creativecommons.org/licenses/by/4.0/. Repackaged from scikit-learn, with species names and column names formatted for teaching.
- Palmer Penguins (344 observations): Horst, A. M., Hill, A. P., & Gorman, K. B. (2020), palmerpenguins, https://allisonhorst.github.io/palmerpenguins/, CC0. Repackaged from the plotnine teaching dataset as CSV with missing values blank.
- Titanic and Ames Housing appear as links for download/import, not bundled copies. Titanic redistribution permission for the Kaggle teaching file has not been established; Ames redistribution was not verified in this release. No private group datasets are bundled.

## Validation and limits
This is a student pilot, not an exhaustively certified statistical package. See VALIDATION.md. Conventional textbook inference methods require researcher assessment of assumptions. Beta tools are not fully checked. Review variable types (numeric codes may represent qualitative variables). Blank cells are missing; nonblank missing codes require review. Excel support covers ordinary XLSX worksheets and cached values, not legacy XLS, formula recalculation or automatic date serial conversion. For time data, use ISO dates or four-digit years; time series remains Beta. Data stays in browser memory, and is not uploaded or saved automatically. Do not commit student data to a public repository.

Test the actual hosted site, Canvas iframe and student browser clipboard/downloads before distributing the link. Copy may be restricted by browser permissions; use Download PNG. Advanced customization and dataset documentation are basic; derived variables, saved sessions, full worksheet exports, and all proposed advanced graph features are not complete.

## Canvas
Use the existing public URL. For an optional embed:
```html
<iframe title="Statistical Analysis Toolkit" src="https://redrubberball.github.io/statistical-analysis-toolkit/" width="100%" height="1000" style="border:0;" allow="clipboard-write" loading="lazy"></iframe>
<p><a href="https://redrubberball.github.io/statistical-analysis-toolkit/" target="_blank" rel="noopener">Open the full toolkit in a new tab</a></p>
```

## V2.1 update
Shared compact output controls, basic graph/table customization, a dedicated correlation label outside the plot, results-first layout, sample dropdown, method-specific help, and direct tool URLs. Full manual axes, gradients, full step-by-step hypothesis navigation, and some advanced controls are not complete. Titanic and Ames remain source-download links. See validation notes.
