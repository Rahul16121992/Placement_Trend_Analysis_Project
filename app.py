# ---------------------------
# IMPORT LIBRARIES (FIRST)
# ---------------------------
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ---------------------------
# PAGE CONFIG
# ---------------------------
st.set_page_config(page_title="Placement Dashboard", layout="wide")

# ---------------------------
# GLASSMORPHISM CSS
# ---------------------------
st.markdown("""
<style>

/* Background */
.stApp {
    background: linear-gradient(135deg, #1f1c2c, #928dab);
}

/* Glass container */
.block-container {
    background: rgba(255, 255, 255, 0.08);
    padding: 20px;
    border-radius: 15px;
    backdrop-filter: blur(10px);
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: rgba(255, 255, 255, 0.1);
    backdrop-filter: blur(10px);
}

/* Metric cards */
[data-testid="metric-container"] {
    background: rgba(255,255,255,0.15);
    border-radius: 10px;
    padding: 15px;
}

/* Text */
h1, h2, h3, h4, h5, h6, p {
    color: white;
}

</style>
""", unsafe_allow_html=True)

# ---------------------------
# LOAD DATA
# ---------------------------
df = pd.read_csv("data/placement_record.csv")

# Seaborn style
sns.set_style("darkgrid")
sns.set_palette("Set2")

# ---------------------------
# TITLE
# ---------------------------
st.markdown("<h1 style='text-align:center;'>🚀 Placement Dashboard</h1>", unsafe_allow_html=True)

# ---------------------------
# SIDEBAR FILTERS
# ---------------------------
st.sidebar.header("🔍 Filters")

company = st.sidebar.selectbox("Select Company", sorted(df['Company'].unique()))
year = st.sidebar.selectbox("Select Year", sorted(df['Year'].unique()))
compare_company = st.sidebar.selectbox("Compare Company", sorted(df['Company'].unique()))

company_df = df[df['Company'] == company]
year_df = df[df['Year'] == year]

# ---------------------------
# METRICS
# ---------------------------
st.subheader("📌 Key Metrics")

col1, col2, col3 = st.columns(3)

col1.metric("Total Students", len(company_df))
col2.metric("Average Package", round(company_df['Package_LPA'].mean(),2))
col3.metric("Max Package", company_df['Package_LPA'].max())

# ---------------------------
# BAR CHART (Top Companies)
# ---------------------------
st.subheader("🏢 Top Hiring Companies")
st.bar_chart(df['Company'].value_counts())

# ---------------------------
# LINE CHART (Trend)
# ---------------------------
st.subheader(f"📈 {company} Year-wise Trend")
year_trend = company_df.groupby('Year')['Package_LPA'].mean()
st.line_chart(year_trend)

# ---------------------------
# COMPARISON
# ---------------------------
st.subheader("📊 Company Comparison")

comp1 = df[df['Company'] == company].groupby('Year')['Package_LPA'].mean()
comp2 = df[df['Company'] == compare_company].groupby('Year')['Package_LPA'].mean()

compare_df = pd.DataFrame({
    company: comp1,
    compare_company: comp2
})

st.line_chart(compare_df)

# ---------------------------
# PIE CHART
# ---------------------------
st.subheader(f"🥧 Domain Distribution - {company}")

domain_counts = company_df['Domain'].value_counts()

fig1, ax1 = plt.subplots()
ax1.pie(domain_counts, labels=domain_counts.index, autopct='%1.1f%%')
st.pyplot(fig1)

# ---------------------------
# BAR CHART (Domain)
# ---------------------------
st.subheader("📊 Domain-wise Placement")
st.bar_chart(domain_counts)

# ---------------------------
# HISTOGRAM + KDE
# ---------------------------
st.subheader("📊 Package Distribution")

fig2, ax2 = plt.subplots()
sns.histplot(df['Package_LPA'], kde=True, ax=ax2)
st.pyplot(fig2)

# ---------------------------
# BOXPLOT
# ---------------------------
st.subheader("📦 Package by Domain")

fig3, ax3 = plt.subplots()
sns.boxplot(x='Domain', y='Package_LPA', data=df, ax=ax3)
plt.xticks(rotation=45)
st.pyplot(fig3)

# ---------------------------
# COUNT PLOT
# ---------------------------
st.subheader("📊 Placement Count by Domain")

fig4, ax4 = plt.subplots()
sns.countplot(x='Domain', data=df, ax=ax4)
plt.xticks(rotation=45)
st.pyplot(fig4)

# ---------------------------
# HEATMAP
# ---------------------------
st.subheader("🔥 Company vs Domain Heatmap")

pivot = df.pivot_table(index='Company', columns='Domain', aggfunc='size', fill_value=0)

fig5, ax5 = plt.subplots(figsize=(10,5))
sns.heatmap(pivot, annot=True, cmap='coolwarm', ax=ax5)
st.pyplot(fig5)

# ---------------------------
# TABLE
# ---------------------------
st.subheader(f"📅 Data for {year}")
st.dataframe(year_df)

# ---------------------------
# OBSERVATIONS
# ---------------------------
st.subheader("🧠 Observations")

avg_pkg = company_df['Package_LPA'].mean()
max_pkg = company_df['Package_LPA'].max()
top_domain = domain_counts.idxmax()

st.write(f"""
- {company} placed {len(company_df)} students  
- Average package: {avg_pkg:.2f} LPA  
- Highest package: {max_pkg:.2f} LPA  
- Most hiring in {top_domain} domain  
""")

if len(year_trend) > 1:
    if year_trend.iloc[-1] > year_trend.iloc[0]:
        st.success("📈 Increasing trend observed")
    else:
        st.warning("📉 Fluctuation observed")

# ---------------------------
# FOOTER
# ---------------------------
st.markdown("---")
st.caption("Developed for Data Science Project 🚀")