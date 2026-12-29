import pandas as pd
import numpy as np

"""Opening messy_orders.csv file"""
clean_csv = pd.read_csv(
    "messy_orders.csv",
)
"""Exploration of file"""
print(f"The shape of file is {clean_csv.shape}")
print(f"The column types of the file are {clean_csv.dtypes}")
print("First five rows are:")
print(clean_csv.head())

"""Column cleaning"""
clean_columns = [str(c).strip().title().replace(" ", "_") for c in clean_csv.columns]
clean_csv.columns = clean_columns
clean_csv = clean_csv.loc[:, ~clean_csv.columns.duplicated(keep="last")]

"""removing BLANK ROWS"""
clean_csv = clean_csv.dropna(how="all")
clean_csv = clean_csv[clean_csv["Order_Id"].str.strip().str.title() != "Total"]
clean_csv = clean_csv.drop_duplicates(keep="first")

"""fixing customer name, emails,status,city"""
clean_csv["Customer_Name"] = clean_csv["Customer_Name"].str.strip().str.title()
clean_csv["Email"] = clean_csv["Email"].str.strip().str.lower()
clean_csv["Status"] = clean_csv["Status"].str.strip().str.title()
clean_csv["City"] = clean_csv["City"].str.strip().str.title()
clean_csv["City"] = clean_csv["City"].replace(
    {
        "Ktm": "Kathmandu",
        "Pokhra": "Pokhara",
    }
)
clean_csv["Email"] = clean_csv["Email"].str.replace("[at]", "@")

"""Fixing quantity and price"""
clean_csv["Qty"] = clean_csv["Qty"].replace(
    {"One": "1", "Two": "2", "one": "1", "two": "2"}
)
clean_csv["Qty"] = (
    pd.to_numeric(clean_csv["Qty"], errors="coerce").abs().astype("Int64")
)
"""Product cleanup"""
clean_csv["Product"] = clean_csv["Product"].str.strip().str.replace(" ", "").str.title()

"""fixing price"""
clean_csv["Unit_Price"] = np.where(
    clean_csv["Product"] == "Webcam", 2500, clean_csv["Unit_Price"]
)
clean_csv["Unit_Price"] = np.where(
    clean_csv["Product"] == "Keyboard", 1200, clean_csv["Unit_Price"]
)
clean_csv["Unit_Price"] = np.where(
    clean_csv["Product"] == "Mouse", 600, clean_csv["Unit_Price"]
)
clean_csv["Unit_Price"] = np.where(
    clean_csv["Product"] == "Monitor", 1800, clean_csv["Unit_Price"]
)
clean_csv["Unit_Price"] = (
    pd.to_numeric(clean_csv["Unit_Price"], errors="coerce").abs().astype("float64")
)

"""Fixing date and time"""
clean_csv["Order_Date"] = pd.to_datetime(
    clean_csv["Order_Date"], format="mixed", dayfirst=True, errors="coerce"
)
"""Finding missing values"""
m_order_id = clean_csv["Order_Id"].isna()
m_customer_name = clean_csv["Customer_Name"].isna()
m_email = clean_csv["Email"].isna()
m_city = clean_csv["City"].isna()
m_order_date = clean_csv["Order_Date"].isna()
m_product = clean_csv["Product"].isna()
m_qty = clean_csv["Qty"].isna()
m_status = clean_csv["Status"].isna()
m_unit_price = clean_csv["Unit_Price"].isna()

"""Finding duplicates"""
d_order_id = clean_csv["Order_Id"].duplicated(keep=False)

"""Adding issues column"""
clean_csv["Issues"] = (
    m_order_id.map({True: "Order id is missing. ", False: ""})
    + m_customer_name.map({True: "Customer name is missing. ", False: ""})
    + m_email.map({True: "Email is missing. ", False: ""})
    + m_city.map({True: "City is missing. ", False: ""})
    + m_order_date.map({True: "Order date is missing. ", False: ""})
    + m_product.map({True: "Product is missing. ", False: ""})
    + m_qty.map({True: "Quantity is missing. ", False: ""})
    + m_status.map({True: "Status is missing. ", False: ""})
    + m_unit_price.map({True: "Unit price is missing. ", False: ""})
    + d_order_id.map({True: "Order id is duplicate.", False: ""})
)
clean_csv["Issues"] = clean_csv["Issues"].str.strip()

"""Adding total column"""
clean_csv["Total"] = np.where(
    clean_csv["Issues"] == "", (clean_csv["Qty"] * clean_csv["Unit_Price"]), 0
)
clean_csv["Total"] = np.where(clean_csv["Status"] == "Cancelled", 0, clean_csv["Total"])

"""reomving notes"""
clean_csv = clean_csv.drop(columns="Notes")

"""Sorting according to valid order and order id"""
clean_csv = clean_csv.sort_values(["Issues", "Order_Id"], ascending=[True, True])

"""Recording the final data"""
clean_csv.to_csv("clean_orders.csv", index=False)
