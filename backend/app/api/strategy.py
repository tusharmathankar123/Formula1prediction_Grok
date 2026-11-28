from fastapi import APIRouter
from pydantic import BaseModel
from typing import Optional

router = APIRouter()

class StrategyRequest(BaseModel):
    season: int
    round: int
    driver_id: str
    weather: Optional[str] = "dry"
    starting_compound: Optional[str] = "medium"

@router.post("/what-if")
async def strategy_what_if(request: StrategyRequest):
    # Placeholder
    return {
        "driver_id": request.driver_id,
        "recommended_strategy": "Soft -> Medium -> Hard",
        "expected_position_gain": 1.2,
        "pit_windows": [18, 42],
        "notes": "Mock response – real tyre degradation and pace models coming soon",
        "inputs": request.model_dump()
    }
