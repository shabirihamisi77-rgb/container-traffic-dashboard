import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# ---------- Page config ----------
st.set_page_config(
    page_title="Tanzania Container Port Traffic",
    page_icon="🚢",
    layout="wide"
)

# ---------- Load data ----------
@st.cache_data
def load_data():
    df = pd.read_csv("container_traffic_clean.csv")
    return df

df = load_data()

# ---------- Color map ----------
COLORS = {
    'Tanzania': '#D62828',
    'Kenya': '#0077B6',
    'Mozambique': '#2A9D8F',
    'South Africa': '#E9C46A'
}

# ---------- Header ----------
st.title("🚢 Container Port Traffic: Tanzania vs Regional Peers")
st.markdown(
    "**Data source:** World Bank / UNCTAD — indicator `IS.SHP.GOOD.TU` "
    "(TEU, annual). **Coverage:** 2010–2024."
)

# ---------- Sidebar filters ----------
st.sidebar.header("Filters")
selected_countries = st.sidebar.multiselect(
    "Countries",
    options=df['country'].unique(),
    default=list(df['country'].unique())
)

year_min, year_max = int(df['year'].min()), int(df['year'].max())
year_range = st.sidebar.slider(
    "Year range",
    min_value=year_min, max_value=year_max,
    value=(year_min, year_max)
)

# ---------- Filter data ----------
dff = df[
    (df['country'].isin(selected_countries)) &
    (df['year'] >= year_range[0]) &
    (df['year'] <= year_range[1])
]

# ---------- KPI cards ----------
st.subheader("📌 Key indicators (latest year in selection)")

kpi_cols = st.columns(len(selected_countries) if selected_countries else 1)
for i, country in enumerate(selected_countries):
    c = dff[dff['country'] == country].sort_values('year')
    if len(c) == 0:
        continue
    latest = c.iloc[-1]
    first = c.iloc[0]
    growth = (latest['teu'] / first['teu'] - 1) * 100
    with kpi_cols[i]:
        st.metric(
            label=country,
            value=f"{latest['teu']/1_000_000:.2f}M TEU",
            delta=f"{growth:+.1f}% vs {int(first['year'])}"
        )

st.divider()

# ---------- Chart 1: Trend ----------
st.subheader("📈 Container Traffic Over Time (million TEU)")

fig1 = px.line(
    dff, x='year', y='teu', color='country',
    color_discrete_map=COLORS, markers=True,
    labels={'year': 'Year', 'teu': 'TEU', 'country': 'Country'}
)
fig1.update_layout(
    yaxis_title="Container traffic (TEU)",
    hovermode='x unified',
    height=450,
    legend_title_text=''
)
fig1.update_yaxes(tickformat=",.0f")
st.plotly_chart(fig1, use_container_width=True)

# ---------- Chart 2: Index ----------
st.subheader("📊 Indexed Growth (first year in selection = 100)")

# Recompute index on filtered data
dff_idx = dff.sort_values(['country', 'year']).copy()
dff_idx['index'] = dff_idx.groupby('country')['teu'].transform(
    lambda s: s / s.iloc[0] * 100
)

fig2 = px.line(
    dff_idx, x='year', y='index', color='country',
    color_discrete_map=COLORS, markers=True,
    labels={'year': 'Year', 'index': 'Index', 'country': 'Country'}
)
fig2.add_hline(y=100, line_dash="dash", line_color="gray", opacity=0.6)
fig2.update_layout(
    yaxis_title="Index (base = 100)",
    hovermode='x unified',
    height=450,
    legend_title_text=''
)
st.plotly_chart(fig2, use_container_width=True)

# ---------- Chart 3: YoY ----------
st.subheader("📉 Year-on-Year Growth (%)")

fig3 = px.bar(
    dff, x='year', y='yoy_%', color='country',
    color_discrete_map=COLORS, barmode='group',
    labels={'year': 'Year', 'yoy_%': 'YoY %', 'country': 'Country'}
)
fig3.add_hline(y=0, line_color="black", line_width=0.8)
fig3.update_layout(height=400, hovermode='x unified', legend_title_text='')
st.plotly_chart(fig3, use_container_width=True)

# ---------- Data table ----------
st.subheader("📋 Clean Data")
st.dataframe(
    dff.sort_values(['country', 'year'])[
        ['country', 'year', 'teu', 'yoy_%', 'index_base100']
    ],
    use_container_width=True,
    height=300
)

# ---------- Findings ----------
st.subheader("🔍 Key Findings")
st.markdown("""
- **Tanzania** grew +174% (359k → 985k TEU) from 2010 to 2024 — ~7.5% CAGR.
- **Kenya** grew +188% and is now ~2× Tanzania's volume — the gap is widening.
- **South Africa** is a mature market (+8%); used as a size benchmark, not growth.
- **Mozambique** is small (+122%) but steadily growing, with data gaps in 2016, 2017, 2024.
- TEU counts **volume, not value**; transshipment is double-counted.
""")

st.caption(
    "Built by Shabiri Juma | Data: World Bank / UNCTAD | "
    "Educational portfolio project — not an audit of port performance."
)
