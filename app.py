import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Page Config
st.set_page_config(
    page_title="Customer Churn Dashboard",
    layout="wide"
)

# Title
st.title("🏦 Customer Segmentation & Churn Analytics")

st.markdown("""
### Executive Summary

This dashboard analyzes customer churn patterns in a European banking dataset.

Key Findings:
- Overall churn rate: 20.37%
- Germany shows the highest churn rate.
- Customers aged 46–60 are most likely to churn.
- Female customers have higher churn rates.
- High-value and inactive customers present significant retention risks.
""")

# Load Data
df = pd.read_csv("European_Bank.csv")

# Sidebar Filters

st.sidebar.header("Filters")

country = st.sidebar.selectbox(
    "Select Geography",
    ["All"] + list(df["Geography"].unique())
)

if country != "All":
    df = df[df["Geography"] == country]

gender = st.sidebar.selectbox(
    "Select Gender",
    ["All"] + list(df["Gender"].unique())
)

if gender != "All":
    df = df[df["Gender"] == gender]

# KPI Section

overall_churn = round(df["Exited"].mean() * 100, 2)
total_customers = len(df)
total_churned = int(df["Exited"].sum())

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Overall Churn Rate (%)", overall_churn)

with col2:
    st.metric("Total Customers", total_customers)

with col3:
    st.metric("Churned Customers", total_churned)

# Dataset Preview

st.subheader("Dataset Preview")
st.dataframe(
    df.drop(columns=["CustomerId", "Surname"]).head()
)

# Geography-wise Churn

st.subheader("Geography-wise Churn Rate")

geo_churn = df.groupby("Geography")["Exited"].mean() * 100

fig, ax = plt.subplots(figsize=(7,4))

geo_churn.plot(kind="bar", ax=ax)

ax.set_ylabel("Churn Rate (%)")
ax.set_xlabel("Geography")

for container in ax.containers:
    ax.bar_label(container, fmt="%.1f")

plt.xticks(rotation=0)
plt.tight_layout()

st.pyplot(fig)

# Age Group Churn

st.subheader("Age Group Churn Rate")

df["AgeGroup"] = pd.cut(
    df["Age"],
    bins=[0, 30, 45, 60, 100],
    labels=["<30", "30-45", "46-60", "60+"]
)

age_churn = df.groupby("AgeGroup")["Exited"].mean() * 100

fig, ax = plt.subplots(figsize=(7,4))

age_churn.plot(kind="bar", ax=ax)

ax.set_ylabel("Churn Rate (%)")
ax.set_xlabel("Age Group")

for container in ax.containers:
    ax.bar_label(container, fmt="%.1f")

plt.xticks(rotation=0)
plt.tight_layout()

st.pyplot(fig)

# Tenure-wise Churn

st.subheader("Tenure-wise Churn Rate")

tenure_churn = df.groupby("Tenure")["Exited"].mean() * 100

fig, ax = plt.subplots(figsize=(7,4))

tenure_churn.plot(kind="bar", ax=ax)

ax.set_ylabel("Churn Rate (%)")
ax.set_xlabel("Tenure")

for container in ax.containers:
    ax.bar_label(container, fmt="%.1f")

plt.xticks(rotation=0)
plt.tight_layout()

st.pyplot(fig)
# High Value Customers

st.subheader("High Value Customer Churn")

high_value = df[df["Balance"] > 100000]

high_value_churn = round(
    high_value["Exited"].mean() * 100,
    2
)

st.metric(
    "High Value Customer Churn Rate (%)",
    high_value_churn
)

st.dataframe(
    high_value[
        ["Geography", "Gender", "Age", "Balance", "Exited"]
    ].head(20)
)

# Drill Down View

st.subheader("Drill Down View")

st.dataframe(df)

st.subheader("Key Recommendations")

st.markdown("""
1. Develop targeted retention strategies for customers aged 46–60.
2. Focus churn reduction efforts in Germany.
3. Improve engagement programs for inactive customers.
4. Monitor high-value customers closely to reduce revenue loss.
5. Provide personalized banking services to improve customer loyalty.
6. Analyze customer product usage and optimize product offerings.
""")