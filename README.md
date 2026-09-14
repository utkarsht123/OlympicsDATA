# Olympics Data Dashboard

An interactive Streamlit dashboard for exploring Summer Olympics medal
data — filter by country and year, and view medal totals through charts
and a sortable table.

## What it does

`app.py` loads `Summer_olympic_Medals.csv` (Year, host country/city,
country, and Gold/Silver/Bronze counts per country per Games) and provides:

- **Sidebar filters** – select one or more countries and a year range
- **Key metrics** – total entries, and total Gold/Silver/Bronze medals for
  the current filter selection
- **Medals by Country** – a stacked bar chart (Plotly) of Gold/Silver/Bronze
  totals per country
- **Medals Over Time** – a line chart of medal counts by year
- **Medals Table** – a sortable table of the filtered results

## Tech stack

- Python, pandas
- Streamlit for the dashboard UI
- Plotly Express for the charts

## Running it

```bash
pip install -r requirements.txt
streamlit run app.py
```

Then open `http://localhost:8501`.

## Note

The app also includes a conditional host-cities map view that only renders
if the dataset has `City`, `Latitude`, and `Longitude` columns — the bundled
`Summer_olympic_Medals.csv` doesn't have these, so that section stays
inactive with the data included here.
