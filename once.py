import os
import socket
import pandas as pd

# Save files in this script's own folder
os.chdir(os.path.dirname(os.path.abspath(__file__)))
socket.setdefaulttimeout(60)

url = ("https://api.weather.gc.ca/collections/aqhi-observations-realtime/items"
       "?f=csv&lang=en&latest=true&limit=500")

df = pd.read_csv(url)
toronto = df[df["location_name_en"].str.contains("Toronto")]
toronto.to_csv("history.csv", mode="a", index=False, header=False)
print(toronto[["location_name_en", "aqhi", "observation_datetime"]])