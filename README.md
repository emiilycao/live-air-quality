# Live Toronto Air Quality Tracker

Collects hourly Air Quality Health Index readings for Toronto
from Environment and Climate Change Canada.

## Question
Does Toronto's official air quality number hide worse air in some neighbourhoods?

## How to run
1. Install pandas: `python3 -m pip install pandas`
2. Run: `python3 live.py`

## Findings (early, from about 2 days of data)

- **The city number is not a simple average.** At 5 pm on Dec 20, the four
  areas averaged 2.01, but the official Toronto value was 2.30.
- **Toronto West often reads exactly 1.00** while the other areas read 2.2 to 2.5.
  This may be a real difference or a problem with that station's data.
  I'm checking how often it happens.
- **The worst area changes.** Toronto North, Toronto West and Toronto Downtown
  have each been worst at different times, but only by 0.1 to 0.2 points.

All readings so far are low risk (below 4). Winter air is usually clean,
so bigger gaps may only appear in summer or during wildfire smoke.

## Next steps
- Count how often each area is worst
- Check whether Toronto West's 1.00 readings are real
- Find out how the official city number is calculated