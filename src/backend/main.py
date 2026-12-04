import pandas as pd
from pathlib import Path

date = "2026-12-04"

DATA_DIR = (
   Path(__file__).parents[2] / "data" / "rapid-bus" / "penang" / date
)

routes = pd.read_csv(DATA_DIR / "routes.txt")

print(routes[["route_short_name", "route_long_name"]])