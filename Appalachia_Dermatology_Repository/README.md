# Dermatologist Access Disparities and Melanoma Outcomes in Appalachian Versus Non-Appalachian US Counties

Reproducibility materials for a county-level ecological dermatology workforce study. **This repository is a documented research archive, not a fully independent end-to-end replication pipeline.** The original exploratory notebook includes local Windows paths, iterative calculations and references to ARC classification files not supplied separately. The frozen master workbook is the reference dataset for the manuscript.

## ADR corrected analysis (December 2026)

The revised Brief Report supersedes the historical workforce summaries in the frozen workbook and archived release. Restrict analyses to the 50 states and DC and finite positive matched population estimates. Of 3,235 records, exclude 91 territorial records and 10 unmatched domestic records (9 Connecticut, 1 Nevada), representing approximately 538 allocated dermatologists. The eligible sample is 3,134 records (423 Appalachian, 2,711 non-Appalachian), with approximately 24,820 allocated dermatologists and 340,760,482 residents. These are eligible-county estimates, not complete national coverage.

| Measure | Corrected result |
|---|---|
| Appalachian density | 4.7943 |
| Non-Appalachian density | 7.4954 |
| Eligible US density | 7.2837 |
| Rate ratio (approximate Poisson 95% CI) | 0.6396 (0.6046–0.6766) |
| Zero dermatologist counties | 186/423 vs 1311/2711 |
| Residents in zero dermatologist counties | 16.0958% vs 6.9879% |
| Filtered mortality correlation | n=575, r=-0.236519, p=9.420531e-09 |
| Filtered incidence correlation | n=2245, r=0.037879, p=0.07274545 |
| Mean mortality/incidence ratio | 0.111357 (n=73) vs 0.099404 (n=505), Welch p=0.049850 |

Densities are per 100,000 residents. All five subregional estimates and both filtered/unfiltered correlations are unchanged. Mortality is missing in 2,553/3,134 eligible records. The ratio comparison is exploratory and sensitive to exclusions. The original workbook and Zenodo v1.0.1 remain unchanged. The values above are from the author's corrected notebook run; the legacy validator is not a validator of the revised geographic eligibility analysis.

To reproduce the revised analysis and Figure 1, open `notebooks/ADR_Final_Corrected_Analysis.ipynb` and run all cells from the project directory or notebooks directory. `notebooks/ADR_Final_Figures.ipynb` preserves the earlier plotting code; its Figure 1 is superseded, but its Figure 2 remains applicable. Both notebooks use repository-relative data discovery and have stored outputs cleared. They have not been rerun after path adaptation.

## Contents
- `data/Appalachia_Master_Analysis_Dataset.xlsx`: frozen analytic county-level data and summary worksheets.
- `data/zip_dermatologist_counts.csv`: original aggregated ZIP-level dermatologist counts (25,392 across 5,029 ZIPs).
- `data/HUD_USPS_ZIP_COUNTY_092025.xlsx`: September 2025 HUD ZIP/county crosswalk.
- `data/co-est2024-pop.xlsx`: Census county population file.
- `data/Melanoma_Incidence_CDC_NIH.csv`, `data/Melanoma_Mortality_CDC_NIH.csv`: original melanoma exports (2018–2022).
- `notebooks/original_exploratory_analysis.ipynb`: original working notebook, with cell outputs cleared to avoid unnecessary embedded plots; **not intended for clean sequential execution**.
- `scripts/validate_repository.py`: recomputes ZIP-to-county allocation and checks headline values against the frozen master.
- `scripts/reconstruct_nppes_filter.py`: explicitly **reconstructed**, unverified extraction script for the large NPPES CSV.

## Data provenance
- NPPES NPI dissemination: https://download.cms.gov/nppes/NPI_Files.html . Dermatology taxonomy `207N00000X` was used in the historical workflow. Exact original NPPES release and additional cleaning/deduplication steps are unverified.
- HUD USPS crosswalk: https://www.huduser.gov/portal/datasets/usps_crosswalk.html (supplied file labeled 09/2025). `TOT_RATIO` used for proportional county allocation and normalized within ZIP.
- US Census Bureau county population estimates: https://www.census.gov/programs-surveys/popest.html (2020–2024 file).
- Appalachian Regional Commission county definitions and subregions: https://www.arc.gov/appalachian-counties-served-by-arc/ . Official subregion definitions: https://www.arc.gov/map/subregions-in-appalachia/ . **The original ARC classification spreadsheet is not included**; classification is preserved in the master workbook. Appalachian records lacking a subregional assignment were retained in the overall Appalachian analysis but excluded from subregional estimates.
- NCI State Cancer Profiles: https://statecancerprofiles.cancer.gov/ (2018–2022 incidence/mortality extracts). Suppressed or unavailable rates are missing, not zero.

## Melanoma correlation analyses

The manuscript figure reports a 99th-percentile-filtered association between county dermatologist density and melanoma mortality (Pearson r approximately -0.24; p < 0.001). The workbook contains 581 counties with usable paired dermatologist-density and melanoma-mortality values; suppressed/unavailable values are treated as missing, not zero. The exploratory incidence correlation is reported in the manuscript text for transparency (2,245 counties after 99th-percentile dermatologist-density filtering; Pearson r = 0.04, p = 0.073). The filtered incidence correlation did not reach statistical significance and is not presented as a separate figure. The 99th-percentile exclusion reduces the influence of extreme dermatologist-density values and improves visualization. Unfiltered sensitivity analyses included 581 mortality cases (Pearson r = -0.208, p < 0.001) and 2,268 incidence cases (Pearson r = 0.071, p < 0.001); both are reported in the manuscript text.

Run `python scripts/validate_melanoma_mortality.py` to recompute the mortality correlation from the frozen workbook. This script calculates the 99th-percentile dermatologist-density threshold among complete mortality/density cases, retaining 575 of 581 paired counties. Independently checked against the supplied workbook: Pearson r = -0.236519, p = 9.42e-09. The script has not been executed through GitHub Actions.

## Validation
```bash
python -m pip install -r requirements.txt
python scripts/validate_repository.py
```
The validator independently reallocates the provided ZIP-level counts with the HUD `TOT_RATIO` method and compares to the frozen county-level dataset. It does **not** regenerate the original ARC assignment, the entire manuscript, or every figure.

## Optional reconstruction of NPPES ZIP-level counts
```bash
python scripts/reconstruct_nppes_filter.py path/to/npidata_pfile.csv reconstructed_zip_counts.csv
```
This script processes NPPES in chunks, selects providers with taxonomy `207N00000X` in any taxonomy column, counts unique NPIs, and uses the first five characters of the practice ZIP. These details are reconstructed assumptions; do not replace the original supplied ZIP counts without confirming exact agreement.

## Caveats before manuscript publication
- Verify original NPPES file release and reconcile any date reported in manuscript.
- Verify the manuscript's figure and text RR/CI values agree.
- Add original ARC classification input, or document an exact version/download.
- Independently regenerate the submitted mortality figure and confirm its exact percentile-filter definition before claiming figure-level reproducibility.
- Confirm source dataset reuse terms and attribution requirements. This repository is already public.
- The research archive is publicly available on GitHub and Zenodo (release v1.0.1). The archived version is fixed; subsequent GitHub edits are not included in that archived release.

## Citation
GitHub: https://github.com/victorlufi/Appalachia-Dermatology-Workforce . Archived release v1.0.1: https://doi.org/10.5281/zenodo.23576584 . All-versions concept DOI: https://doi.org/10.5281/zenodo.23576583 .
