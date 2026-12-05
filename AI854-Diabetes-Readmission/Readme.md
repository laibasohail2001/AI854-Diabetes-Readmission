AI-854 Semester Project: 30-Day Diabetic Hospital Readmission

Reproducible code repository for Collection Forensics, Calibration, and Cost-Aware Decision Analysis for 30-Day Diabetic Hospital Readmission.

Team Members

Laiba Sohail (538825)

Syeda Nimrah Adil (536787)

Data Provenance

Dataset: Diabetes 130-US Hospitals for Years 1999–2008 (UCI Machine Learning Repository, ID 296)

DOI / License: 10.24432/C5230J (CC BY 4.0)

Anchor Paper: Strack et al., BioMed Research International, 2014 (doi:10.1155/2014/781670)

Relative Path: data/diabetic_data.csv (auto-downloaded into data/ on first run if absent)

Setup & Reproduction

Install dependencies:

pip install -r requirements.txt



Open and run AI854_Diabetes130_Analysis.ipynb top-to-bottom (SEED = 42).

Outputs generated in figures/:

Cells 1–3: Missingness/selection audit (figures/fig1_collection_audit.pdf) and Table I cleaning log

Cells 4–5 & 8: ECDF, age-stratified rates (figures/fig2_eda_stratified.pdf), CR3/HHI, ARR/RR, stratified correlation, and OLS/Box-Cox diagnostics (Table II)

Cells 6–7: Split-leakage audit, Logistic vs. Platt-calibrated HGB, reliability diagram, and cost-aware thresholding (figures/fig3_model_calibration_cost.pdf, Table III)

Cell 9: IID vs. patient-cluster bootstrap 95% CIs (B = 2,000), subgroup cost audit, and permutation importance (figures/fig4_subgroup_importance.pdf, Table IV)