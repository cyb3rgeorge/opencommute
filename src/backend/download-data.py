import requests
import zipfile
import io
from pathlib import Path
from datetime import date

category = "rapid-bus-penang"

URL = f"https://api.data.gov.my/gtfs-static/prasarana?category={category}"

DATA_DIR = (
    Path(__file__).parents[2] / "data" / "rapid-bus" / "penang" / str(date.today())
)

response = requests.get(URL, timeout=60)
response.raise_for_status()

DATA_DIR.mkdir(parents=True, exist_ok=True)

with zipfile.ZipFile(io.BytesIO(response.content)) as file:
    file.extractall(DATA_DIR)

print(f"Data downloaded and extracted to {DATA_DIR}")