import os
import json
import time
from pathlib import Path
from typing import Optional, Dict, Any
import httpx
import pandas as pd

# Cache directory relative to the project root (works on any machine)
PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent.parent  # backend/app/services → project root
CACHE_DIR = PROJECT_ROOT / "data" / "cache"
CACHE_DIR.mkdir(parents=True, exist_ok=True)

BASE_URL = "https://api.jolpi.ca/ergast/f1"
USER_AGENT = "F1PredictionEngine/0.1 (educational)"

class JolpicaClient:
    def __init__(self, cache_ttl: int = 3600):
        self.cache_ttl = cache_ttl
        self.client = httpx.Client(timeout=30.0, headers={"User-Agent": USER_AGENT})

    def _cache_path(self, key: str) -> Path:
        return CACHE_DIR / f"{key}.json"

    def _get_cached(self, key: str) -> Optional[Dict]:
        path = self._cache_path(key)
        if path.exists():
            mtime = path.stat().st_mtime
            if time.time() - mtime < self.cache_ttl:
                with open(path) as f:
                    return json.load(f)
        return None

    def _set_cache(self, key: str, data: Dict):
        path = self._cache_path(key)
        with open(path, "w") as f:
            json.dump(data, f)

    def get(self, endpoint: str, params: Optional[Dict] = None) -> Dict[str, Any]:
        """Fetch from Jolpica with simple file caching."""
        cache_key = endpoint.replace("/", "_") + (f"_{hash(str(params))}" if params else "")
        cached = self._get_cached(cache_key)
        if cached:
            return cached

        url = f"{BASE_URL}/{endpoint}.json"
        try:
            resp = self.client.get(url, params=params or {})
            resp.raise_for_status()
            data = resp.json()
            self._set_cache(cache_key, data)
            return data
        except Exception as e:
            print(f"Jolpica fetch error for {endpoint}: {e}")
            # Return empty structure on failure
            return {"MRData": {"RaceTable": {"Races": []}}}

    def get_race_results(self, season: int, round_num: Optional[int] = None) -> Dict:
        if round_num:
            return self.get(f"{season}/{round_num}/results")
        return self.get(f"{season}/results")

    def get_qualifying(self, season: int, round_num: int) -> Dict:
        return self.get(f"{season}/{round_num}/qualifying")

    def get_driver_standings(self, season: int) -> Dict:
        return self.get(f"{season}/driverstandings")

    def get_constructor_standings(self, season: int) -> Dict:
        return self.get(f"{season}/constructorstandings")

    def get_schedule(self, season: int) -> Dict:
        return self.get(f"{season}")

# Singleton for the app
jolpica = JolpicaClient()
