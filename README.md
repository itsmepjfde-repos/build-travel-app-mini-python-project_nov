# Travel Booking Application

This is a reorganized copy of the Travelapp project. The original project
folder remains unchanged. The application is structured as a Python package
with separate API, service, repository, database, and Streamlit layers.

## Database setup

The local `.env` file was copied from the original project as requested.
Connection settings are loaded by `src/travelapp/core/config.py`. Keep `.env`
local and do not commit it.

The MySQL database and tables must already exist. The one-time schema and
sample-data bootstrap script is `migrations/versions/0001_initial_schema_and_seed.sql`.
Do not run it again against an already populated database.

## Install

From this folder, install the package into the Python environment:

```powershell
..\myenvnov\Scripts\python.exe -m pip install -e .
```

## Run

Start the API:

```powershell
..\myenvnov\Scripts\python.exe -m uvicorn travelapp.main:app --reload
```

API routes are under `/api/v1`; interactive documentation is available at
`http://127.0.0.1:8000/docs`.

Start the Streamlit client in a separate terminal:

```powershell
..\myenvnov\Scripts\python.exe -m streamlit run .\apps\streamlit\app.py
```

The client uses `http://127.0.0.1:8000` by default. Set `TRAVEL_API_URL` to a
different API host (without the `/api/v1` suffix).

Run the console application:

```powershell
..\myenvnov\Scripts\python.exe -m travelapp.cli
```

## Structure

- `src/travelapp/api/v1/routes/` contains HTTP endpoints.
- `src/travelapp/schemas/` contains request models.
- `src/travelapp/services/` contains validation and business operations.
- `src/travelapp/repositories/` contains SQL access.
- `src/travelapp/db/` owns pooled connections and transaction scopes.
- `src/travelapp/core/` contains shared settings, errors, and logging.
- `apps/streamlit/` contains the UI.
- `data/fixtures/` preserves the original JSON sample files.
- `migrations/versions/` contains the original MySQL bootstrap SQL.
- `docs/` preserves the original project prompt.
- `src/travelapp/legacy/json_storage.py` preserves the unused JSON helper.
