# Atlas Airways | Casablanca flight performance

How does punctuality change during the busiest months? This portfolio project explores six European routes from Casablanca in 2025 using Python, Power Query, DAX and Power BI. Atlas Airways is fictional. All 72 monthly route records are simulated.

![Atlas Airways dashboard with monthly passenger traffic, seat load and on-time arrivals](dashboard.png)

[Watch the 22-second web demo](demo.mp4) · [Explore the data](Routes.csv) · [View the DAX measures](DAX.txt)

## What the data shows

Across 6,698 departures, 1,016,327 passengers occupied 81.7% of available seats. Overall, 80.0% of flights arrived less than 15 minutes late.

August had both the highest seat load (91.3%) and the lowest on-time arrival rate (72.8%). These patterns reflect the simulated seasonality. They do not establish that fuller flights cause delays.

## Explore the project

- **Web dashboard** — Download the repository, extract it and open `index.html` in a browser. Press Play to cycle through months or select a destination. The web demo runs independently of Power BI.
- **Power BI** — Extract [Atlas-PowerBI.zip](Atlas-PowerBI.zip) and open Atlas.pbip in Power BI Desktop with both adjacent project folders intact. Refresh the model and select Route animation for the monthly scatter plot. The project structure was checked against JSON schemas. Desktop playback remains unverified.
- **Reproduce the data** — Run `python generate.py` from the repository root. The script uses a fixed seed and writes [Routes.csv](Routes.csv) in the root directory. The Power BI model and web dashboard each embed a snapshot, so regenerating the CSV does not automatically update them.

## Metric definitions

| Metric | Calculation |
| --- | --- |
| Flights | Sum of departures |
| Passengers | Sum of travellers |
| Seat load | Total travellers divided by total seats |
| On-time rate | Arrivals less than 15 minutes late divided by total departures |

The two rates use totals across the selected records, so busier routes carry more weight.

**Author** — Yahya
