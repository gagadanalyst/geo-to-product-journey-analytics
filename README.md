# GEO-to-Product Journey Analytics

Measuring generative engine visibility, AI-driven acquisition and downstream product engagement using GEO, GA4 and Python.

## Project Documentation

- [Project Goals](docs/PROJECT_GOALS.md)
- [Project Execution Plan](docs/PROJECT_EXECUTION_PLAN.md)
- [Project Specification](docs/PROJECT_SPEC.md)
- [Project Progress and Restart Notes](docs/PROJECT_PROGRESS.md)

## Repository data

GEO prompt-runner outputs and derived analytical data are stored locally under collected_geo_data/:

- collected_geo_data/raw/ — append-only raw JSONL responses.
- collected_geo_data/processed/ — structured outputs and DuckDB data.

Collected data is excluded from Git and should be backed up separately. Static platform data used by the website belongs under src/data/.
