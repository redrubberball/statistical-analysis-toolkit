# Statistical Analysis Toolkit — V1 pilot

A static, browser-based statistics workspace. No server or API key is required. The JavaScript, styles, and ZIP library are bundled locally. The existing Statistics Lab is independent and does not need to be changed.

## Publish on GitHub Pages

1. Create a new GitHub repository named `statistical-analysis-toolkit` (public for ordinary free GitHub Pages hosting).
2. Extract the release ZIP. Upload the files **inside** the extracted folder to the repository root. Ensure `index.html`, `app.js`, `stats.js`, `style.css`, `samples.js` and `jszip.min.js` are alongside one another.
3. In Settings → Pages, choose Deploy from a branch, `main`, `/ (root)`, and Save.
4. Open the Pages address displayed by GitHub after deployment. It will normally look like `https://YOUR-USERNAME.github.io/statistical-analysis-toolkit/`.
5. Test the site before sharing with students. Nothing is deployed by downloading this package.

## Canvas embedding

Replace YOUR-USERNAME with your actual GitHub username, then paste into the Canvas HTML editor:

```html
<iframe title="Statistical Analysis Toolkit" src="https://YOUR-USERNAME.github.io/statistical-analysis-toolkit/" width="100%" height="1000" style="border:0;" allow="clipboard-write" loading="lazy"></iframe>
<p><a href="https://YOUR-USERNAME.github.io/statistical-analysis-toolkit/" target="_blank" rel="noopener">Open the full toolkit in a new tab</a></p>
```

For a direct tool, append `?tool=quantitative&embed=1` (replace the tool identifier as appropriate). Available identifiers:

- categorical, quantitative, compare, cross, scatter, grouped-scatter, time
- ci-prop, ci-mean, ci-props, ci-means, ci-paired
- ht-prop, ht-mean, ht-props, ht-means, ht-paired, ht-chi, ht-corr

## Working scope

CSV/TSV and basic XLSX import (worksheet selection), editable variable types and display names, one analysis filter, basic dataset documentation and preview; descriptive graph families, conditional/joint tables, time aggregation, five confidence interval methods and seven hypothesis test methods. Independent means supports pooled, Welch and conservative df. Tests include hypothesis setup, optional claim/direction/decision checks, and P-value or critical-value evidence. Numerical tables and PNGs are designed around the statistical appendix; images are white regardless of interface theme and carry the approved Created with signature. ZIP exports collect selected components. Optional interpretation guides are collapsed. System/light/dark themes and primary accent preferences persist locally if storage is available.

## Pilot limits and checks before student use

- Excel import reads ordinary XLSX XML and cached values; it does not calculate formulas or guarantee conversion of Excel date serials, custom cell formats, legacy XLS, or encrypted files. For dates use ISO date text or four-digit years in CSV. Test actual workbooks.
- Missing blanks are excluded per analysis. Other missing codes require review; no automatic imputation or outlier removal.
- Uploaded data remains in browser memory; no dataset is persisted automatically. Do not commit student datasets to a public repository.
- The bundled Titanic teaching subset is from the instructor's teaching file (source: Kaggle Titanic competition); check redistribution permission before public deployment. The fictional Orange Blossom bike dataset is instructor-supplied. To omit Titanic, remove its object from `window.SAMPLES` in samples.js, or use the included public-safe package with only the fictional sample. No group project datasets are included.
- Advanced graph customization, saved sessions, derived variables, additional sample datasets, full dataset/variable worksheet export, back-to-back stems, fully combined layouts, advanced time-series panels, and advanced graph types are not complete. Current customization is limited; do not assume all design mockups have been implemented.
- Inference uses conventional textbook models, not robust or exact alternatives. Researcher checks remain necessary. The numerical engine was compared with SciPy on selected cases; this is not exhaustive statistical certification.
- Test actual GitHub hosting, Canvas iframe, image clipboard, download and ZIP saving on student browsers. Clipboard may be blocked; use Download PNG or open the full toolkit. Large dataset performance and mobile accessibility are not exhaustively tested.
- `verify_stats.py` is an optional developer test (Python/SciPy/Node), not required by the website.
