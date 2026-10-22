# SkillBridge – Skill Exchange Platform (SDG 17)
A Python + Streamlit peer-to-peer skill exchange app. Data is stored in CSV files; analysis uses Pandas/NumPy; charts use Plotly.

## Run (Windows / macOS / Linux)
    python -m venv venv
    venv\\Scripts\\activate          # Windows   |   source venv/bin/activate   # macOS/Linux
    pip install -r requirements.txt
    streamlit run app.py
(Optional) `python generate_data.py` regenerates the sample CSVs in `data/` (erases edits).

## Structure
    app.py                      Home page (intro, SDG 17, navigation, live metrics)
    utils.py                    Shared CSV I/O + reusable CRUD page
    pages/1_Skill_Providers.py  Madhava
    pages/2_Skills.py           Seshaditya
    pages/3_Skill_Exchanges.py  Maheswar
    pages/4_Reviews_Ratings.py  Vinith
    data/*.csv                  Four connected datasets

## Features
- Per dataset: search, multi-filters, sorting, CSV download, add, update, delete, analysis tab with metrics and charts.
- Flow: Providers -> Skills -> Exchanges -> Reviews (dropdowns draw from earlier datasets).
- Exchange workflow statuses: Requested, Accepted, In Progress, Completed, Cancelled.

## Data-integrity rules
- Auto-generated unique IDs; required fields must be filled.
- An exchange needs two different people and two different skills.
- Reviews can only be written for **Completed** exchanges.
- An exchange that still has reviews cannot be deleted.

## Limitations
Sample data is demonstration data, not real people; obtain consent before storing real personal information.
This is a local academic prototype: no authentication, no multi-user concurrency, CSV storage only. Back up `data/` before editing.

## Testing checklist
Create/update/delete on every page; try blank fields; try reviewing a non-completed exchange; try deleting an exchange that has reviews; restart the app and confirm CSV persistence.
