import os
import socket
import time
import pandas as pd

# Save files in this script's own folder
os.chdir(os.path.dirname(os.path.abspath(__file__)))

# Give up on a download after 60 seconds instead of waiting forever
socket.setdefaulttimeout(60)

url = ("https://api.weather.gc.ca/collections/aqhi-observations-realtime/items"
       "?f=csv&lang=en&latest=true&limit=500")

while True:
    try:
        # Get the newest readings and keep only Toronto
        df = pd.read_csv(url)
        toronto = df[df["location_name_en"].str.contains("Toronto")]
        print("\nChecked at", time.strftime("%H:%M"))
        print(toronto[["location_name_en", "aqhi", "observation_datetime"]])

        # Save them
        toronto.to_csv("history.csv", mode="a", index=False, header=False)

        # Compare the worst area with the citywide number
        city = toronto.loc[toronto["location_name_en"] == "Toronto", "aqhi"].iloc[0]
        areas = toronto[toronto["location_name_en"] != "Toronto"]
        worst = areas.loc[areas["aqhi"].idxmax()]
        gap = worst["aqhi"] - city
        print(f"Worst area: {worst['location_name_en']}, {gap:.2f} above the city number")
        wait = 15 * 60
    except Exception as error:
        print(time.strftime("%H:%M"), "Will try again in 1 minute:", error)
        wait = 60
    time.sleep(wait)