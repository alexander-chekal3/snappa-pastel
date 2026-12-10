"""Collect readings from a few weather stations and summarize them."""
from __future__ import annotations

import asyncio
import re
from dataclasses import dataclass, field
from datetime import datetime
from typing import Iterable

STATION_ID = re.compile(r"^[A-Z]{3}-\d{4}$")
MAX_RETRIES = 3


@dataclass(frozen=True)
class Reading:
    station: str
    temp_c: float
    humidity: int
    taken_at: datetime = field(default_factory=datetime.now)

    @property
    def temp_f(self) -> float:
        return self.temp_c * 9 / 5 + 32


class StationError(Exception):
    """Raised when a station sends something we can't use."""


def retry(times: int = MAX_RETRIES):
    def wrap(fn):
        async def inner(*args, **kwargs):
            for attempt in range(1, times + 1):
                try:
                    return await fn(*args, **kwargs)
                except StationError as err:
                    print(f"attempt {attempt}/{times} failed: {err}")
            return None
        return inner
    return wrap


@retry()
async def fetch(station: str) -> Reading:
    if not STATION_ID.match(station):
        raise StationError(f"bad station id {station!r}")
    await asyncio.sleep(0.1)
    return Reading(station, temp_c=18.5, humidity=64)


def summarize(readings: Iterable[Reading]) -> dict[str, float]:
    temps = [r.temp_c for r in readings if r is not None]
    if not temps:
        return {"count": 0}
    return {
        "count": len(temps),
        "avg_c": round(sum(temps) / len(temps), 1),
        "max_c": max(temps),
    }


async def main() -> None:
    stations = ["DEN-0001", "BOS-0420", "bad id"]
    readings = await asyncio.gather(*(fetch(s) for s in stations))
    print(summarize(readings))


if __name__ == "__main__":
    asyncio.run(main())
