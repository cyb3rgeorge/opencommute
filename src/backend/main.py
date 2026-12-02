import pandas as pd
from pathlib import Path

DATA_DIR = (
    Path(__file__).parents[2] / "data" / "penang" / "rapid-bus-penang"
)

routes = pd.read_csv(DATA_DIR / "routes.txt")

print(routes[["route_short_name", "route_long_name"]])