# Formula 1 Prediction Engine

Web dashboard for race outcome probabilities, championship forecasts, and strategy analysis.

## Tech Stack
- **Frontend**: Next.js (React + TypeScript + Tailwind)
- **Backend**: FastAPI (Python)
- **ML / Data**: scikit-learn, XGBoost, pandas, FastF1, Jolpica API
- **Storage**: Local Parquet / SQLite (expandable to Postgres)

## Quick Start

### Option 1: Docker (recommended)
```bash
cd f1-prediction-engine
docker-compose up --build
```
- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- API Docs: http://localhost:8000/docs

### Option 2: Local development

**Backend**
```bash
cd backend
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows
pip install -r requirements.txt
uvicorn app.main:app --reload
```

**Frontend**
```bash
cd frontend
npm install
npm run dev
```

## Project Structure
```
f1-prediction-engine/
├── backend/          # FastAPI application
│   ├── app/
│   │   ├── main.py
│   │   ├── api/      # prediction, championship, strategy routers
│   │   ├── models/   # ML model loading
│   │   ├── data/     # data ingestion
│   │   └── services/ # business logic
│   └── requirements.txt
├── frontend/         # Next.js dashboard
│   └── app/          # pages (Race Hub, etc.)
├── data/             # cached datasets (Parquet, etc.)
├── models/           # trained model artifacts
└── docker-compose.yml
```

## Current Status (v0.2)
- Jolpica client with file-based caching (`app/services/jolpica.py`)
- Race predictions now use real recent results for a simple form-based heuristic
- Championship endpoint returns live standings-derived projections
- Basic Race Hub page that fetches and displays win/podium probabilities
- Ready for full feature engineering and XGBoost models


## Next Steps
1. Implement Jolpica / OpenF1 data ingestion
2. Feature engineering and model training
3. Replace mock responses with real predictions
4. Expand dashboard views (Championship Tracker, Strategy Explorer)
5. Add caching and background update jobs

## Data Sources
- Jolpica (historical results & standings)
- OpenF1 / FastF1 (telemetry, tyres, sessions)
- Local cache to respect rate limits
