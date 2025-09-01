# FinCrime + Cyber Portfolio

This repo hosts the **Horton track** (FinCrime + Cyber):
- Ingestion → Feature engineering → Modeling → Explainability → Monitoring
- Streamlit app: `streamlit_apps/riskops_app/`

## Structure
- `src/` — Python packages
- `configs/` — YAML configs
- `data/` — raw/curated/rejects (gitignored)
- `models/` — registry + artifacts (artifacts gitignored)
- `notebooks/` — EDA, features, modeling, monitoring
- `streamlit_apps/` — RiskOps dashboard (deploy to Streamlit Cloud)
- `docs/` — diagrams, screenshots, model card

## Quickstart
```bash
conda env create -f env/environment.yml
conda activate riskops
pip install -r streamlit_apps/riskops_app/requirements.txt
