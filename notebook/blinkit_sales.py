import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
import streamlit as st

st.set_page_config(
    page_title="Blinkit Sales Analysis",
    layout="wide"
)

st.title("Blinkit Sales Analysis")
st.markdown(
    """
    This dashboard presents an end-to-end business analysis of Blinkit grocery sales data.
    The objective is to identify sales trends, product performance, and actionable insights.
    """
)

@st.cache_data
def load_data():
    return pd.read_csv("data/data.csv")

df = load_data()
# df = pd.read_csv("D:\Blinkit_Sales_Analysis\data\data.csv")
st.title("Blinkit Sales Analytics")
st.header("Data Overview")
print(df.head())
st.dataframe(df.head())

print(df.info())
st.write(df.dtypes)
print(df.describe())
st.dataframe(df.head())

print(df.isnull().sum()) ## we found two missing values
st.dataframe(df.isnull().sum())



# Data Cleaning step

# now we handle those two misssing values
st.header("Data Cleaning")
df["Item_Weight"] = df["Item_Weight"].fillna(df["Item_Weight"].mean()) ## this will add the mean of all values in the item weight
df["Outlet_Size"] = df["Outlet_Size"].fillna(df["Outlet_Size"].mode()[0]) ## Finds the most frequently occurring value and then return a series

df.drop_duplicates(inplace=True) # now we will drop duplicate values
print(df.isnull().sum())
st.dataframe(df.isnull().sum())

# the dataset is cleaned now we will begin the EDA
st.sidebar.title("EDA Navigation")

eda_section = st.sidebar.selectbox(
    "Select Analysis",
    [
        "Overview",
        "Sales Distribution",
        "Category Performance",
        "Pricing Analysis",
        "Outlet Analysis"
    ]
)

# 1) we will begin with the overview of the