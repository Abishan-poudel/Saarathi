import pandas as pd

clean = pd.read_csv(
    "clean_orders.csv",
)

print(f"The total revenue is Rs {clean["Total"].sum()}.")

hig_earner = clean.groupby("Product")["Total"].sum().idxmax()
hig_earner_total = clean.groupby("Product")["Total"].sum().max()
print(f"The product that earns the most is {hig_earner} earning Rs {hig_earner_total}")

hig_seller = clean.groupby("Product")["Qty"].sum().idxmax()
hig_seller_total = clean.groupby("Product")["Qty"].sum().max()
print(
    f"The product that sells the most is {hig_seller} with {hig_seller_total} units sold"
)
city_wise = clean.groupby("City")["Total"].sum().sort_values(ascending=False)
print("The city wise classification is as follows:")
print(city_wise.to_string())
print("")
print("Status wise share")

no_issues = clean[
    clean["Issues"].isna() | clean["Issues"].astype(str).str.strip().eq("")
]
share = (
    no_issues["Status"]
    .value_counts(normalize=True)
    .mul(100)
    .round(2)
    .rename("share_%")
    .reset_index()
)
print(share.to_string(index=False))
