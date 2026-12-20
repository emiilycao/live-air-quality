import time
import pandas as pd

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
    except Exception as error:
        print("Will try again:", error)
    time.sleep(15 * 60)