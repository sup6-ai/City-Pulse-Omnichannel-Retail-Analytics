import pandas as pd
import numpy as np

df = pd.read_csv("data/raw_data.csv")

print(df.head())
print(df.info())
print(df.isnull().sum())

print("Exact duplicate rows:", df.duplicated().sum())
print("Duplicate transaction IDs:", df["Transaction_ID"].duplicated().sum())

df = df.drop_duplicates()
df = df.drop_duplicates(subset="Transaction_ID", keep="first")
print("Records after removing duplicates:", len(df))

for column in df.select_dtypes(include="object").columns:
    df[column] = df[column].str.strip()
df["Customer_Segment"] = df["Customer_Segment"].str.title()
df["Product_Category"] = df["Product_Category"].str.title()
df["Order_Status"] = df["Order_Status"].str.title()

print(df["Customer_Segment"].value_counts())
print(df["Order_Status"].value_counts())
df["Store_City"] = df["Store_City"].str.strip().str.lower()

city_mapping = {
    "mumbai": "Mumbai",
    "mumabi": "Mumbai",
    "pune": "Pune",
    "bengaluru": "Bengaluru",
    "bangalore": "Bengaluru",
    "delhi": "Delhi",
    "new delhi": "Delhi",
    "hyderabad": "Hyderabad",
    "hyd": "Hyderabad"
}

df["Store_City"] = df["Store_City"].replace(city_mapping)
df["Customer_Segment"] = df["Customer_Segment"].replace("Vip", "VIP")
print(df["Store_City"].value_counts())

df["Payment_Method"] = df["Payment_Method"].str.lower()
payment_mapping = {
    "cc": "Credit Card",
    "credit card": "Credit Card",
    "dc": "Debit Card",
    "debit card": "Debit Card",
    "wallet": "Digital Wallet",
    "digital wallet": "Digital Wallet",
    "upi": "UPI",
    "cash": "Cash"
}
df["Payment_Method"] = df["Payment_Method"].replace(payment_mapping)

df["Payment_Method"] = df["Payment_Method"].fillna("Unknown")
print(df["Payment_Method"].value_counts())


df["Order_Date"] = pd.to_datetime(
    df["Order_Date"],
    format="mixed",
    dayfirst=True,
    errors="coerce"
)


before_cleaning = len(df)

df = df.dropna(subset=["Order_Date"])
removed_rows = before_cleaning - len(df)
print("Invalid date rows removed:", removed_rows)
print("Records after date cleaning:", len(df))

df["Quantity"] = df["Quantity"].replace({
    "two": "2",
    "three": "3"
})

df["Quantity"] = pd.to_numeric(
    df["Quantity"],
    errors="coerce"
)

before_cleaning = len(df)

df = df[(df["Quantity"] > 0) & (df["Quantity"] <= 100)]


df["Quantity"] = df["Quantity"].astype(int)

print("Invalid quantity rows removed:", before_cleaning - len(df))
print("Records after quantity cleaning:", len(df))

df["Unit_Price"] = df["Unit_Price"].astype(str).str.replace("$", "", regex=False)
df["Unit_Price"] = df["Unit_Price"].str.replace(",", "", regex=False)

df["Unit_Price"] = pd.to_numeric(
    df["Unit_Price"],
    errors="coerce"
)


df.loc[df["Unit_Price"] <= 0, "Unit_Price"] = np.nan


df["Unit_Price"] = df.groupby("Product_SKU")["Unit_Price"].transform(
    lambda x: x.fillna(x.median())
)

print("Missing prices:", df["Unit_Price"].isnull().sum())
print("Price data type:", df["Unit_Price"].dtype)


df["Discount_Pct"] = df["Discount_Pct"].astype(str).str.replace("%", "", regex=False)


df["Discount_Pct"] = pd.to_numeric(
    df["Discount_Pct"],
    errors="coerce"
)

df.loc[df["Discount_Pct"] > 1, "Discount_Pct"] = (
    df.loc[df["Discount_Pct"] > 1, "Discount_Pct"] / 100
)


df.loc[
    (df["Discount_Pct"] < 0) | (df["Discount_Pct"] > 0.80),
    "Discount_Pct"
] = np.nan

df["Discount_Pct"] = df["Discount_Pct"].fillna(0.0)
print("Missing discounts:", df["Discount_Pct"].isnull().sum())
print("Discount range:", df["Discount_Pct"].min(), "to", df["Discount_Pct"].max())

zone_mapping = {
    "Mumbai": "West",
    "Pune": "West",
    "Bengaluru": "South",
    "Hyderabad": "South",
    "Delhi": "North"
}

df["Store_Zone"] = df["Store_Zone"].fillna(
    df["Store_City"].map(zone_mapping)
)
print("Missing store zones:", df["Store_Zone"].isnull().sum())

zone_mapping = {
    "Mumbai": "West",
    "Pune": "West",
    "Bengaluru": "South",
    "Hyderabad": "South",
    "Delhi": "North"
}

df["Store_Zone"] = df["Store_Zone"].fillna(
    df["Store_City"].map(zone_mapping)
)
print("Missing store zones:", df["Store_Zone"].isnull().sum())


df["Customer_ID"] = df["Customer_ID"].fillna("GUEST")
print("Missing customer IDs:", df["Customer_ID"].isnull().sum())


df["Customer_Segment"] = df["Customer_Segment"].fillna("Regular")
print("Missing customer segments:", df["Customer_Segment"].isnull().sum())
print(df["Customer_Segment"].value_counts())


df["Delivery_Days"] = df["Delivery_Days"].astype(str).str.replace(
    " days", "", regex=False
)
df["Delivery_Days"] = pd.to_numeric(
    df["Delivery_Days"],
    errors="coerce"
)
df.loc[df["Delivery_Days"] < 0, "Delivery_Days"] = np.nan
df["Delivery_Days"] = df["Delivery_Days"].fillna(
    df["Delivery_Days"].median()
)
df["Delivery_Days"] = df["Delivery_Days"].astype(int)

print("Missing delivery days:", df["Delivery_Days"].isnull().sum())
print("Delivery days data type:", df["Delivery_Days"].dtype)
df["Customer_Rating"] = pd.to_numeric(
    df["Customer_Rating"],
    errors="coerce"
)

df.loc[
    (df["Customer_Rating"] < 1) | (df["Customer_Rating"] > 5),
    "Customer_Rating"
] = np.nan

df["Customer_Rating"] = df.groupby("Product_Category")["Customer_Rating"].transform(
    lambda x: x.fillna(x.median())
)

df["Customer_Rating"] = df["Customer_Rating"].round(1)

print("Missing customer ratings:", df["Customer_Rating"].isnull().sum())
print("Rating range:", df["Customer_Rating"].min(), "to", df["Customer_Rating"].max())

df["Gross_Revenue"] = df["Quantity"] * df["Unit_Price"]

df["Net_Revenue"] = (
    df["Gross_Revenue"] * (1 - df["Discount_Pct"])
)
print("Total Gross Revenue:", df["Gross_Revenue"].sum())
print("Total Net Revenue:", df["Net_Revenue"].sum())


df["Order_Month"] = df["Order_Date"].dt.to_period("M").astype(str)
df["Order_DayOfWeek"] = df["Order_Date"].dt.day_name()

print("Monthly data:")
print(df["Order_Month"].value_counts().sort_index())
print("\nDay of week data:")
print(df["Order_DayOfWeek"].value_counts())
print("\nFinal missing values:")
print(df.isnull().sum())
print("\nFinal dataset shape:", df.shape)
df.to_csv("data/cleaned_data.csv", index=False)
print("\nCleaned dataset saved successfully!")