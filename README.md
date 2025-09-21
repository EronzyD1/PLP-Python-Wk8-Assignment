# Frameworks_Assignment with JSON Support

This project explores the CORD-19 dataset (metadata) with Streamlit.

## Files
- app.py — Streamlit app, works with CSV or JSON metadata
- analysis.py — Quick linear analysis (also supports JSON)
- metadata_sample.csv — small sample for testing
- scripts/json_to_csv.py — convert JSON to CSV
- scripts/peek_json.py — preview JSON structure
- requirements.txt — dependencies

## Run
```bash
python -m venv .venv
.venv\Scripts\activate   # Windows
pip install -r requirements.txt
streamlit run app.py
```

Put your file (CSV or JSON) in the project root. Examples:
- metadata.csv
- metadata.json
- CORD-19-research-challenge-metadata.json

Then choose it from the sidebar in the app.

© 2025
