import streamlit as st


import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Page title
st.title("Bitcoin Market Sentiment Dashboard")

# Load datasets
sentiment = pd.read_csv("fear_greed_index.csv")
trader = pd.read_csv("historical_data.csv")

# Dataset information
st.header("Dataset Overview")

st.write("Sentiment Dataset Shape:", sentiment.shape)
st.write("Trader Dataset Shape:", trader.shape)

# Display sample data
st.subheader("Sentiment Dataset")
st.dataframe(sentiment.head())

st.subheader("Trader Dataset")
st.dataframe(trader.head())

# Example chart
st.header("Market Sentiment Distribution")

fig, ax = plt.subplots(figsize=(8,5))

sns.countplot(
    x='classification',
    data=sentiment,
    palette='viridis',
    ax=ax
)

plt.xticks(rotation=45)

st.pyplot(fig)

#Step 1 - Project Information 

st.markdown("""
### Project Objective
This dashboard analyzes the relationship between Bitcoin market sentiment and trader behavior.

The analysis focuses on:
- Trader profitability
- Trade frequency
- Trade size
- Market sentiment trends
- Behavioral segmentation
""")

#STEP 2 — Data Cleaning Section
# Convert timestamps
trader['Timestamp IST'] = pd.to_datetime(
    trader['Timestamp IST'],
    format='%d-%m-%Y %H:%M'
)

# Extract date
trader['date'] = trader['Timestamp IST'].dt.date

sentiment['date'] = pd.to_datetime(sentiment['date']).dt.date

#STEP 3 — Merge Both Datasets
merged = pd.merge(
    trader,
    sentiment,
    on='date',
    how='inner'
)

st.write("Merged Dataset Shape:", merged.shape)

#STEP 4 — Trade Frequency Analysis
st.header("Trade Frequency by Market Sentiment")

fig, ax = plt.subplots(figsize=(8,5))

sns.countplot(
    x='classification',
    data=merged,
    palette='viridis',
    ax=ax
)

for p in ax.patches:
    ax.annotate(
        f'{int(p.get_height())}',
        (p.get_x() + p.get_width()/2., p.get_height()),
        ha='center',
        va='bottom'
    )

plt.xticks(rotation=45)

st.pyplot(fig)

#STEP 5 — Average Trade Size Analysis
st.header("Average Trade Size by Sentiment")

fig, ax = plt.subplots(figsize=(8,5))

sns.barplot(
    x='classification',
    y='Size USD',
    data=merged,
    palette='coolwarm',
    ax=ax
)

plt.xticks(rotation=45)

st.pyplot(fig)

#STEP 6 — Insights Section
st.header("Key Insights")

st.markdown("""
### Insights
- Fear sentiment days showed higher average trade sizes.
- Greed periods had increased trade frequency.
- Neutral sentiment showed relatively balanced trader activity.
- Extreme greed periods had lower average trade size.
""")

#STEP 7 — Strategy Recommendations
st.header("Strategy Recommendations")

st.markdown("""
### Suggested Strategies
1. Reduce leverage during fear periods to minimize risk.
2. Increase trade monitoring during greed periods due to higher activity.
3. Focus on medium trade sizes during neutral sentiment conditions.
""")


