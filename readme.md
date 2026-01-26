## Blinkit Sales Analysis

Blinkit Sales Analysis Dashboard
Project Overview:-

This project is an end-to-end exploratory data analysis (EDA) of Blinkit grocery sales data, built using Python and Streamlit. The objective of the dashboard is to analyze sales performance across products, categories, price ranges, visibility, and outlets, and present the insights through interactive visualizations.

The project focuses on understanding how pricing, product type, and outlet characteristics influence overall sales.

Tech Stack :-

Python

Pandas

NumPy

Matplotlib

Seaborn

Streamlit

Dataset Description :-

The dataset contains transactional-level grocery sales data with the following key attributes:

Item details (Item Identifier, Item Type, Item MRP, Item Visibility, Item Weight)

Sales information (Item Outlet Sales)

Outlet details (Outlet Identifier, Outlet Type, Outlet Size, Outlet Location Type, Establishment Year)

Data Cleaning :-

The following data cleaning steps were performed:

Missing values in Item_Weight were filled using the mean value

Missing values in Outlet_Size were filled using the most frequent category (mode)

Duplicate records were removed

A new feature Price_Band was created from Item_MRP to categorize products into price ranges

Feature Engineering :-

A new column Price_Band was created using item MRP to group products into:

Low Price

Mid Price

High Price

Premium

This feature is used extensively in pricing and visibility analysis.

EDA Sections Implemented :-
Overview

Dataset preview

Data types and structure

Summary statistics

Missing value analysis

Pricing Analysis

Relationship between Item MRP and Item Outlet Sales using scatter plots

Sales comparison across product categories segmented by price bands

Analysis of how different price ranges perform within each product category

Visibility Analysis

Average item visibility across different price bands

Understanding how product visibility varies with pricing

Outlet Analysis

Sales performance comparison based on outlet type and outlet location

Identification of high-performing outlet segments based on total sales

Visualizations

The dashboard includes:-

Scatter plots for MRP vs Sales

Bar charts for category-wise and price-band-wise sales

Bar charts for visibility analysis

Clean, readable plots with proper labels and rotated axis text where required

Application Interface :-

Built using Streamlit with a sidebar-based EDA navigation

Each analysis section is rendered conditionally using dropdown selection

Visualizations update dynamically based on selected analysis

Current Status :-

Data loading, cleaning, and feature engineering completed

Pricing Analysis implemented with category and visibility breakdown

Outlet Analysis implemented for sales comparison

Dashboard is functional and deployed on Streamlit
