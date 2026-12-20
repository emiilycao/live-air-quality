import time
import pandas as pd

url = ("https://api.weather.gc.ca/collections/aqhi-observations-realtime/items"
       "?f=csv&lang=en&latest=true&limit=500")

while True:
    try:
        df = pd.read_csv(url)
        toronto = df[df["location_name_en"].str.contains("Toronto")]
        print("\nChecked at", time.strftime("%H:%M"))
        print(toronto[["location_name_en", "aqhi", "observation_datetime"]])
        toronto.to_csv("history.csv", mode="a", index=False, header=False)
    except Exception as error:
        print("Will try again:", error)
    time.sleep(15 * 60)