import pandas as pd
from pathlib import Path

DATE = "2026-12-04"
DATA_DIR = (
   Path(__file__).parents[2] / "data" / "rapid-bus" / "penang" / DATE
)

def printRouteData():
   routes = pd.read_csv(DATA_DIR / "routes.txt")
   routes = routes.sort_values(by="route_id", axis=0)
   print(routes[["route_id", "route_short_name", "route_long_name"]])


# create list of trips
# routeid, headsign, start, end?, start_time, end_time?
# trips.txt -> route.txt + stop_times.txt
# stop_times.txt -> stops.txt
def createTripsList() -> pd.DataFrame:
   trips = pd.read_csv(DATA_DIR / "trips.txt")
   routes = pd.read_csv(DATA_DIR / "routes.txt")
   stop_times = pd.read_csv(DATA_DIR / "stop_times.txt")
   stops = pd.read_csv(DATA_DIR / "stops.txt")

   trips_list = pd.merge(left=trips, right=routes, on="route_id")
   trips_list = pd.merge(left=trips_list, right=stop_times, on="trip_id")
   trips_list = pd.merge(left=trips_list, right=stops, on="stop_id")

   trips_list = trips_list.sort_values(by="route_id", axis=0)
   return trips_list[["route_id", "route_short_name", "trip_headsign", "stop_name", "arrival_time"]]

trip_list = createTripsList()
trip_list = trip_list.set_index("route_id")
with open(Path(__file__).parents[2] / "src" / "backend" / "trip_list.txt", "w") as f:
   f.write(trip_list.to_string())