import json
from urllib.request import urlopen

import pandas as pd

url = (
    "https://power.larc.nasa.gov/api/temporal/daily/point"
    "?parameters=PRECTOTCORR,T2M,T2M_MAX,T2M_MIN,RH2M,WS10M,PS"
    "&community=AG"
    "&latitude=10.985&longitude=39.270"  # Tulu Awuliya (approximate)
    "&start=20150101&end=20251231"
    "&format=JSON"
)

with urlopen(url) as response:
    data = json.load(response)

df = pd.DataFrame(data["properties"]["parameter"])
df.index = pd.to_datetime(df.index, format="%Y%m%d")
df.index.name = "date"
df.to_csv("weather.csv")

print(df.head())
print(df.shape)