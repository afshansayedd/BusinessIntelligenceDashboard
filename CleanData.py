import pandas as pd
raw_path = "Data/RawSalesData.csv"
cleaned_path = "Data/CleanedSalesData.csv"
df = pd.read_csv(raw_path)

df = df.drop_duplicates(subset=["Order_ID"], keep="first").copy()

df["Region"] = df["Region"].fillna("Central").astype(str).str.strip()
df["Region"] = df["Region"].replace({"": "Central", "nan": "Central"})
df["Customer_Segment"] = df["Customer_Segment"].astype(str).str.strip()
df["Product_Category"] = df["Product_Category"].astype(str).str.strip()
df["Product_Name"] = df["Product_Name"].astype(str).str.strip()

df["Order_Date"] = pd.to_datetime(df["Order_Date"])
for col in ["Units_Sold", "Unit_Price", "Discount", "Shipping_Cost"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")

df["Gross_Sales"] = (df["Units_Sold"] * df["Unit_Price"]).round(2)
df["Discount_Amount"] = (df["Gross_Sales"] * df["Discount"]).round(2)
df["Net_Sales"] = (df["Gross_Sales"] - df["Discount_Amount"]).round(2)
df["Estimated_Profit"] = (df["Net_Sales"] * 0.38 - df["Shipping_Cost"]).round(2)

df = df.sort_values("Order_Date").reset_index(drop=True)
df.to_csv(cleaned_path, index=False)

print(f"Cleaned dataset saved to {cleaned_path}. Total rows: {len(df)}")