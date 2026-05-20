import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Load Dataset
df = pd.read_csv("European_Bank (1).csv")

# Age Group Creation
bins = [18,30,45,60,100]
labels = ['<30','30-45','46-60','60+']

df['AgeGroup'] = pd.cut(
    df['Age'],
    bins=bins,
    labels=labels
)

# Title
st.title("European Banking Churn Dashboard")

# KPI
overall_churn = df['Exited'].mean()*100

st.metric(
    "Overall Churn Rate",
    f"{overall_churn:.2f}%"
)

# Geography-wise churn
geo_churn = df.groupby('Geography')['Exited'].mean()*100

st.subheader("Geography-wise Churn")

fig, ax = plt.subplots()

sns.barplot(
    x=geo_churn.index,
    y=geo_churn.values,
    ax=ax
)

st.pyplot(fig)

# Gender-wise churn
gender_churn = df.groupby('Gender')['Exited'].mean()*100

st.subheader("Gender-wise Churn")

fig2, ax2 = plt.subplots()

sns.barplot(
    x=gender_churn.index,
    y=gender_churn.values,
    ax=ax2
)

st.pyplot(fig2)

# Age-wise churn
age_churn = df.groupby('AgeGroup')['Exited'].mean()*100

st.subheader("Age-wise Churn")

fig3, ax3 = plt.subplots()

sns.barplot(
    x=age_churn.index,
    y=age_churn.values,
    ax=ax3
)

st.pyplot(fig3)
# Active vs Inactive Customers

active_churn = df.groupby(
    'IsActiveMember'
)['Exited'].mean()*100

st.subheader("Active vs Inactive Customer Churn")

fig4, ax4 = plt.subplots()

sns.barplot(
    x=active_churn.index,
    y=active_churn.values,
    ax=ax4
)

st.pyplot(fig4)

# Credit Score Churn

bins2 = [300,580,700,900]
labels2 = ['Low','Medium','High']

df['CreditBand'] = pd.cut(
    df['CreditScore'],
    bins=bins2,
    labels=labels2
)

credit_churn = df.groupby(
    'CreditBand'
)['Exited'].mean()*100

st.subheader("Credit Score-wise Churn")

fig5, ax5 = plt.subplots()

sns.barplot(
    x=credit_churn.index,
    y=credit_churn.values,
    ax=ax5
)

st.pyplot(fig5)
