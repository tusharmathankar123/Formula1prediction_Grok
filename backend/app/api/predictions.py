from fastapi import APIRouter
from pydantic import BaseModel
from typing import List, Optional
from app.services.jolpica import jolpica

router = APIRouter()

class DriverPrediction(BaseModel):
    driver_id: str
    driver_name: str
    win_probability: float
    podium_probability: float
    points_probability: float
    expected_position: float
    recent_form_points: Optional[int] = None

class RacePredictionResponse(BaseModel):
    season: int
    round: int
    predictions: List[DriverPrediction]
    model_version: str = "v0.2-form-based"
    data_source: str = "Jolpica + simple form heuristic"

@router.get("/race/{season}/{round_num}")
async def get_race_prediction(season: int, round_num: int):
    # Pull real recent results to compute simple form
    results = jolpica.get_race_results(season)
    races = results.get("MRData", {}).get("RaceTable", {}).get("Races", [])
    
    # Aggregate recent form (last 3 races or all available)
    form = {}
    for race in races[-3:]:
        for res in race.get("Results", []):
            did = res["Driver"]["driverId"]
            name = f"{res['Driver']['givenName']} {res['Driver']['familyName']}"
            pts = int(float(res.get("points", 0)))
            if did not in form:
                form[did] = {"name": name, "points": 0, "races": 0}
            form[did]["points"] += pts
            form[did]["races"] += 1

    # Simple heuristic: higher recent points → higher win prob (normalized)
    total_form = sum(v["points"] for v in form.values()) or 1
    predictions = []
    for did, info in sorted(form.items(), key=lambda x: x[1]["points"], reverse=True)[:10]:
        raw = info["points"] / total_form
        predictions.append(DriverPrediction(
            driver_id=did,
            driver_name=info["name"],
            win_probability=min(0.45, raw * 1.8),
            podium_probability=min(0.75, raw * 2.5),
            points_probability=min(0.98, raw * 3.0 + 0.4),
            expected_position=max(1.5, 8 - raw * 20),
            recent_form_points=info["points"]
        ))

    # Fallback mock if no data
    if not predictions:
        predictions = [
            DriverPrediction(driver_id="verstappen", driver_name="Max Verstappen", win_probability=0.35, podium_probability=0.65, points_probability=0.95, expected_position=2.1),
        ]

    return RacePredictionResponse(season=season, round=round_num, predictions=predictions)

@router.get("/standings/{season}")
async def get_standings(season: int):
    standings = jolpica.get_driver_standings(season)
    lists = standings.get("MRData", {}).get("StandingsTable", {}).get("StandingsLists", [])
    if lists:
        return lists[0].get("DriverStandings", [])
    return []

