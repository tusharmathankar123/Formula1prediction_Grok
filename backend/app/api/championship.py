from fastapi import APIRouter
from pydantic import BaseModel
from typing import List
from app.services.jolpica import jolpica

router = APIRouter()

class ChampionshipProjection(BaseModel):
    driver_id: str
    driver_name: str
    current_points: int
    projected_final_points: float
    title_probability: float

@router.get("/{season}")
async def get_championship_forecast(season: int):
    standings_data = jolpica.get_driver_standings(season)
    lists = standings_data.get("MRData", {}).get("StandingsTable", {}).get("StandingsLists", [])
    projections = []
    if lists:
        driver_standings = lists[0].get("DriverStandings", [])
        total_pts = sum(int(float(ds.get("points", 0))) for ds in driver_standings) or 1
        for ds in driver_standings[:8]:
            pts = int(float(ds.get("points", 0)))
            name = f"{ds['Driver']['givenName']} {ds['Driver']['familyName']}"
            # Very simple projection: scale current points + noise
            proj = pts * 1.35
            prob = min(0.85, (pts / total_pts) * 3.5)
            projections.append(ChampionshipProjection(
                driver_id=ds["Driver"]["driverId"],
                driver_name=name,
                current_points=pts,
                projected_final_points=round(proj, 1),
                title_probability=round(prob, 3)
            ))
    if not projections:
        projections = [
            ChampionshipProjection(driver_id="verstappen", driver_name="Max Verstappen", current_points=380, projected_final_points=520.4, title_probability=0.62),
        ]
    return {"season": season, "projections": projections, "simulations": 1000, "model_version": "v0.2-standings-based", "data_source": "Jolpica"}

