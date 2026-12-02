
# Part 1 — Anusri: Core Platform
Owns the main Streamlit application, dashboard, input handling, configuration and integration bridge.
## Included
- `app.py`: central application and navigation flow
- `core/`: settings, TXT/PDF extraction and module integration
- `ui/`: dashboard and sidebar components
- `requirements.txt`, `.env.example`, documentation and sample input
## Run after integration
Extract the Part 2 and Part 3 modules into this project's `modules/` folder, then:
```bash
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
streamlit run app.py
```
Demo mode is enabled by default; no API key is needed for the offline demonstration.
