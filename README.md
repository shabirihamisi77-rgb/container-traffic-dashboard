Tanzania Container Port Traffic Dashboard

Interactive dashboard comparing container port traffic (TEU) in Tanzania against Kenya, Mozambique, and South Africa from 2010 to 2024.

Problem

Container traffic data for Tanzanian ports is available from international sources but is not easy to explore or compare with neighbouring countries. This dashboard makes that data accessible through a simple, interactive web app.

What This Project Does

· Loads and cleans World Bank / UNCTAD container traffic data (IS.SHP.GOOD.TU)
· Displays Tanzania's TEU trends from 2010 to 2024
· Compares Tanzania with Kenya, Mozambique, and South Africa
· Presents the data through an interactive Streamlit dashboard

Tools Used

· Python
· Pandas
· Plotly
· Streamlit

Data Source

World Bank / UNCTAD — indicator IS.SHP.GOOD.TU (Container port traffic, TEU)

How to Run Locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

Files

File Purpose
app.py Main Streamlit dashboard code
container_traffic_clean.csv Cleaned dataset used by the dashboard
requirements.txt Python dependencies
runtime.txt Python runtime version

Author

Shabiri Hamisi — GitHub
