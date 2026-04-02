import streamlit as st
import pandas as pd
 

#Task 1 - Build Sales App

##Displays a title and a short subheader describing the app
st.title("Sales Summary Dashboard")
st.subheader("A simple app to view sales data by category.")
 
##Creates a small hardcoded pandas DataFrame with at least 5 rows and 3 columns: Product, Category, and Sales
data = {
    "Product":  ["Laptop", "Mouse", "Keyboard", "Monitor", "Headphones"],
    "Category": ["Electronics", "Accessories", "Accessories", "Electronics", "Accessories"],
    "Sales":    [120000, 15000, 22000, 75000, 18000],
}
 
df = pd.DataFrame(data)
st.write(df)


# ##Adds a selectbox that lets the user filter the table by Category
# selected_category = st.selectbox(
#     label="Select a Category",
#     options=df["Category"].unique()  # pulls the unique category values from the column
# )


# filtered_df = df[df["Category"] == selected_category]
 
# ##Display the filtered DataFrame
# st.dataframe(filtered_df)



#Task 2  Add a Sidebar

# Selectbox moved into the sidebar
selected_category = st.sidebar.selectbox(
    label="Select a Category",
    options=df["Category"].unique()
)
 
# Filter the DataFrame based on selection
filtered_df = df[df["Category"] == selected_category]
 
# Display the filtered DataFrame
st.dataframe(filtered_df)
 
# Line chart of Sales for the selected category
st.subheader("\n Line chart for Product vs Sales")
st.line_chart(filtered_df.set_index("Product")["Sales"])