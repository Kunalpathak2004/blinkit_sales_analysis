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
st.header("Data Overview")
st.subheader("Sample Records")
print(df.head())
st.dataframe(df.head())

st.subheader("Dataset Structure")
print(df.info())
st.write(df.dtypes)

st.subheader("Describing the data")
print(df.describe())
st.dataframe(df.describe())

print(df.isnull().sum()) ## we found two missing values
# st.dataframe(df.isnull().sum())



# Data Cleaning step

# now we handle those two misssing values
# st.header("Data Cleaning")
df["Item_Weight"] = df["Item_Weight"].fillna(df["Item_Weight"].mean()) ## this will add the mean of all values in the item weight
df["Outlet_Size"] = df["Outlet_Size"].fillna(df["Outlet_Size"].mode()[0]) ## Finds the most frequently occurring value and then return a series

df.drop_duplicates(inplace=True) # now we will drop duplicate values
print(df.isnull().sum())

# price_bins = [0, 100, 200, 500]
# price_labels = ["Low Price", "Mid Price", "High Price"]

# df["Price_Band"] = pd.cut(
#     df["Item_MRP"],
#     bins=price_bins,
#     labels=price_labels
# )

# the dataset is cleaned now we will begin the EDA
if "Price_Band" not in df.columns:
    max_mrp = df["Item_MRP"].max()

    price_bins = [0, 100, 200]

    if max_mrp>200:
        price_bins.append(500)
    
    price_bins.append(max_mrp + 1)
    price_bins = sorted(set(price_bins))
    price_labels = [
    "Low Price", 
    "Mid Price", 
    "High Price", 
    "Premium"] [:len(price_bins) - 1]

    df["Price_Band"] = pd.cut(
        df["Item_MRP"],
        bins=price_bins,
        labels=price_labels,
        include_lowest=True
    )
total_sales = df["Item_Outlet_Sales"].sum()
avg_sales = df["Item_Outlet_Sales"].mean()
total_products = df["Item_Identifier"].nunique()
total_outlets = df["Outlet_Identifier"].nunique()
avg_sales_perOutlet = (
    df.groupby("Outlet_Identifier")["Item_Outlet_Sales"]
    .sum()
    .mean()
)
category_sales = (
    df.groupby("Item_Type")["Item_Outlet_Sales"]
    .sum()
    .sort_values(ascending=False))

item_price_category = (
    df.groupby(["Item_Type", "Price_Band"])["Item_Outlet_Sales"]
      .sum()
)

item_price_outlet = (
    df.groupby(["Outlet_Type", "Price_Band"])["Item_Outlet_Sales"]
      .sum()
)

item_price_visibility = (
    df.groupby(["Outlet_Type", "Price_Band"])["Item_Visibility"]
      .mean()
)

top_category = category_sales.head(10)

outlet_sales = (
    df.groupby(["Outlet_Type","Outlet_Location_Type"])["Item_Outlet_Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)
outlet_sales_df = outlet_sales.reset_index()

st.sidebar.title("EDA Navigation")

eda_section = st.sidebar.selectbox(
    "Select Analysis",
    [
        "Overview",
        "Data Cleaning",
        "Sales Distribution",
        "Category Performance",
        "Pricing Analysis",
        "Visibility Analysis",
        "Outlet Analysis"
    ]
)
st.write("Selected:", eda_section)


# 1) we will begin with the overview of the dataset
# the KPIs generated for this are total_sales,avg_sales,total_products,total_outlets,avg_sales_perOutlet
# total_sales = df["Item_Outlet_Sales"].sum()
# avg_sales = df["Item_Outlet_Sales"].mean()
# total_products = df["Item_Identifier"].nunique()
# total_outlets = df["Outlet_Identifier"].nunique()
# avg_sales_perOutlet = (
#     df.groupby("Outlet_Identifier")["Item_Outlet_Sales"]
#     .sum()
#     .mean()
# )
# category_sales = (
#     df.groupby("Item_Type")["Item_Outlet_Sales"]
#     .sum()
#     .sort_values(ascending=False))
# if "Price_Band" not in df.columns:
#     price_bins = [0, 100, 200, 500, df["Item_MRP"].max()]
#     price_labels = ["Low Price", "Mid Price", "High Price", "Premium"]

#     df["Price_Band"] = pd.cut(
#         df["Item_MRP"],
#         bins=price_bins,
#         labels=price_labels,
#         include_lowest=True
#     )






if eda_section == "Overview":
    st.write("Overview section rendered")
    st.header("Business Overview")

    col1,col2,col3,col4 = st.columns(4)
    col1.metric("Total Sales", f"{total_sales:,.0f}")
    col2.metric("Avg Product Sales", f"{avg_sales:,.0f}")
    col3.metric("Total Products", total_products)
    col4.metric("Total Outlets", total_outlets)

    st.markdown('''
                Insight:
                The dataset provode the total and average sales of the

''')
    
elif eda_section == "Data Cleaning":
    st.header("Data Cleaning")
    st.dataframe(df.isnull().sum())
    st.markdown('''
                "This is showing the cleaning part of the dataset where the missing values are handled and duplicate items are removed
                "''')
elif eda_section == "Sales Distribution":
    st.header("Sales Distribution")

    fig, ax = plt.subplots()
    sns.histplot(df["Item_Outlet_Sales"], bins=30, ax=ax)
    ax.set_xlabel("Sales")
    ax.set_ylabel("Number of Products")

    st.pyplot(fig)
    st.markdown('''The above graph shows the distribution of Sales in blinkit. It shows the number of products reaching the particular sales range and what is the volume of those products''')

elif eda_section == "Category Performance":
    st.header("Product Performance by Category of Product")

    fig, ax = plt.subplots(figsize = (10,5))
    sns.barplot(
        x = top_category.values,
        y = top_category.index
    )
    ax.set_xlabel("Sales of Product")
    ax.set_ylabel("Category of Product")

    st.pyplot(fig)
    st.markdown('''The above barchart showcases the top 10 product categories based on their sales performance''')

elif eda_section == "Pricing Analysis":
    st.header("Pricing Analysis")

    st.subheader("MRP vs Outlet sales of Item")
    fig,ax = plt.subplots(figsize = (10,8))
    sns.scatterplot(
        data=df,
        x = "Item_MRP",
        y = "Item_Outlet_Sales",
        ax = ax
    )
    ax.set_xlabel("MRP of the Product")
    ax.set_ylabel("Sales of the product")
    st.pyplot(fig)
    
    st.subheader("MRP of Item vs Category of Item")
    category_price_df = item_price_category.reset_index()
    fig, ax = plt.subplots(figsize = (14,6))
    sns.barplot(
        data = category_price_df,
        x = "Item_Type",
        y = "Item_Outlet_Sales",
        hue = "Price_Band",
        ax=ax
        
    )
    ax.set_xlabel("Type of Product")
    ax.set_ylabel("Sales of Product")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    st.pyplot(fig)

    st.markdown('''"The Pricing Analysis shows us two different things:
    1) The Sales of the product based on their MRP,From this we get to know whether people are buying more expensive items or non-expensive and how many of such items are performing well
    2) The Sales of the item based on their Type,getting to know which type of item is performing best and making more profits"''')


elif eda_section ==  "Visibility Analysis":
    st.header("Visibility Analysis")
    st.subheader("MRP of Item vs Visibility of Item")
    visibility_price_df = item_price_visibility.reset_index()
    fig, ax = plt.subplots(figsize = (14,6))
    sns.barplot(
        data = visibility_price_df,
        x = "Price_Band",
        y = "Item_Visibility",
        ax=ax
        
    )
    ax.set_xlabel("Price Range of Product")
    ax.set_ylabel("Average Visibility of Product")
    plt.tight_layout()
    st.pyplot(fig)
    st.markdown('''"From the above analysis we get to know that the Products with different Price Ranges are how much visible to the users"''')

elif eda_section == "Outlet Analysis":
    st.header("Performance of Outtlets based on their Sales")
    
    fig,ax = plt.subplots(figsize = (14,6))
    sns.barplot(
        data = outlet_sales_df,
        x = "Outlet_Location_Type",
        y = "Item_Outlet_Sales",
        ax=ax
    )
    ax.set_xlabel("Location tiers of the Outlet")
    ax.set_ylabel("Sales of the Item on Outlets")
    plt.tight_layout()
    st.pyplot(fig)
    st.markdown('''"This analysis tells about how much are the different city tier location outlets contributing in sales of the products"''')