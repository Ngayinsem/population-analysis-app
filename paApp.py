import streamlit as st
import pandas as pd

# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title="Population Analysis App", layout="wide")

# ---------------- DATA (FIXED) ----------------
data = {
    "Year": list(range(2010, 2023)),
    "India": [1200, 1215, 1230, 1250, 1270, 1290, 1310, 1330, 1350, 1370, 1390, 1410, 1430],
    "USA": [310, 312, 314, 316, 318, 320, 322, 324, 326, 328, 330, 332, 334],
    "China": [1340, 1350, 1360, 1370, 1380, 1390, 1400, 1410, 1420, 1430, 1440, 1445, 1450],
    "UK": [63, 64, 65, 66, 67, 68, 68.5, 69, 69.5, 70, 70.5, 71, 71.5],
    "Japan": [128, 127.5, 127, 126.5, 126, 125.5, 125, 124.5, 124, 123.5, 123, 122.5, 122]
}

df = pd.DataFrame(data)

# ---------------- TITLE ----------------
st.title("📊 Population Analysis Dashboard")
st.markdown("Analyze population trends, growth, and statistics across countries.")

# ---------------- REGION SELECT ----------------
region = st.selectbox("🌍 Select Region", df.columns[1:])

# ---------------- CALCULATIONS ----------------
total_population = df[region].iloc[-1]
growth_rate = ((df[region].iloc[-1] - df[region].iloc[0]) / df[region].iloc[0]) * 100
max_population = df[region].max()
min_population = df[region].min()

# ---------------- DASHBOARD ----------------
st.subheader("📊 Key Statistics")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Population", f"{total_population} Million")
col2.metric("Growth Rate", f"{growth_rate:.2f}%")
col3.metric("Highest Population", f"{max_population} Million")
col4.metric("Lowest Population", f"{min_population} Million")

# ---------------- YEAR FILTER ----------------
st.subheader("🔍 Filter by Year")

year = st.slider(
    "Select Year",
    int(df["Year"].min()),
    int(df["Year"].max()),
    int(df["Year"].max())
)

selected_value = df[df["Year"] == year][region].values[0]

st.info(f"Population in {region} ({year}): {selected_value} Million")

# ---------------- LINE CHART ----------------
st.subheader("📈 Population Growth Trend")
st.line_chart(df.set_index("Year")[region])

# ---------------- BAR CHART ----------------
st.subheader("📊 Year-wise Comparison")
st.bar_chart(df.set_index("Year")[region])

# ---------------- DATA TABLE ----------------
st.subheader("📋 Dataset Preview")
st.dataframe(df)

# ---------------- FOOTER ----------------
st.markdown("---")
st.caption("Developed using Python & Streamlit")