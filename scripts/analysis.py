import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os

df = pd.read_csv("data/cleaned_data.csv")
print("Dataset loaded successfully!")
print("Dataset shape:", df.shape)
print(df.head())


completed_orders = df[df["Order_Status"] == "Completed"]
total_orders = len(df)
completed_count = len(completed_orders)
total_revenue = completed_orders["Net_Revenue"].sum()
average_order_value = total_revenue / completed_count


print("\n--- BASIC BUSINESS KPIs ---")
print("Total Orders:", total_orders)
print("Completed Orders:", completed_count)
print("Completed Order Revenue:", round(total_revenue, 2))
print("Average Order Value:", round(average_order_value, 2))


city_sales = completed_orders.groupby("Store_City")["Net_Revenue"].sum()
city_sales = city_sales.sort_values(ascending=False)
print("\n--- CITY-WISE SALES ---")
print(city_sales.round(2))



category_sales = completed_orders.groupby("Product_Category")["Net_Revenue"].sum()
category_sales = category_sales.sort_values(ascending=False)
print("\n--- PRODUCT CATEGORY SALES ---")
print(category_sales.round(2))



top_products = completed_orders.groupby("Product_SKU")["Net_Revenue"].sum()
top_products = top_products.sort_values(ascending=False).head(5)
print("\n--- TOP 5 PRODUCTS ---")
print(top_products.round(2))



monthly_sales = completed_orders.groupby("Order_Month")["Net_Revenue"].sum()
print("\n--- MONTHLY REVENUE ---")
print(monthly_sales.round(2))



monthly_growth = monthly_sales.pct_change() * 100
print("\n--- MONTH-OVER-MONTH GROWTH ---")
print(monthly_growth.round(2))



weekday_sales = completed_orders.groupby("Order_DayOfWeek")["Net_Revenue"].sum()
print("\n--- WEEKDAY REVENUE ---")
print(weekday_sales.sort_values(ascending=False).round(2))


segment_sales = completed_orders.groupby("Customer_Segment")["Net_Revenue"].sum()
segment_sales = segment_sales.sort_values(ascending=False)
print("\n--- CUSTOMER SEGMENT REVENUE ---")
print(segment_sales.round(2))


known_customers = completed_orders[completed_orders["Customer_ID"] != "GUEST"]
customer_orders = known_customers.groupby("Customer_ID")["Transaction_ID"].count()
repeat_customers = customer_orders[customer_orders > 1]
total_customers = len(customer_orders)
repeat_count = len(repeat_customers)
repeat_percentage = (repeat_count / total_customers) * 100

print("\n--- REPEAT CUSTOMER ANALYSIS ---")
print("Total Unique Customers:", total_customers)
print("Repeat Customers:", repeat_count)
print("Repeat Customer Percentage:", round(repeat_percentage, 2), "%")


status_counts = df["Order_Status"].value_counts()
print("\n--- ORDER STATUS DISTRIBUTION ---")
print(status_counts)

status_percentage = df["Order_Status"].value_counts(normalize=True) * 100
print("\n--- ORDER STATUS PERCENTAGE ---")
print(status_percentage.round(2))


status_counts = df["Order_Status"].value_counts()
print("\n--- ORDER STATUS DISTRIBUTION ---")
print(status_counts)

status_percentage = df["Order_Status"].value_counts(normalize=True) * 100
print("\n--- ORDER STATUS PERCENTAGE ---")
print(status_percentage.round(2))


status_revenue = df.groupby("Order_Status")["Net_Revenue"].sum()
print("\n--- REVENUE BY ORDER STATUS ---")
print(status_revenue.round(2))



delivery_rating = df.groupby("Delivery_Days")["Customer_Rating"].mean()
print("\n--- DELIVERY DAYS VS CUSTOMER RATING ---")
print(delivery_rating.round(2))


discount_analysis = completed_orders.groupby("Discount_Pct")["Net_Revenue"].agg(["count", "mean", "sum"])
print("\n--- DISCOUNT ANALYSIS ---")
print(discount_analysis.round(2))


payment_analysis = completed_orders.groupby("Payment_Method")["Net_Revenue"].agg(["count", "sum"])
print("\n--- PAYMENT METHOD ANALYSIS ---")
print(payment_analysis.sort_values(by="sum", ascending=False).round(2))



zone_sales = completed_orders.groupby("Store_Zone")["Net_Revenue"].sum()
print("\n--- STORE ZONE SALES ---")
print(zone_sales.sort_values(ascending=False).round(2))


# City-wise Revenue
# os.makedirs("outputs/graphs", exist_ok=True)
# plt.figure(figsize=(8, 5))
# city_sales.plot(kind="bar")
# plt.title("City-wise Revenue")
# plt.xlabel("City")
# plt.ylabel("Revenue (₹)")
# plt.xticks(rotation=45)
# plt.tight_layout()
# plt.savefig("outputs/graphs/city_revenue.png")
# plt.show()
# print("City-wise revenue graph saved successfully!")


# Revenue by Product Category
# plt.figure(figsize=(8, 5))
# category_sales.plot(kind="bar")
# plt.title("Revenue by Product Category")
# plt.xlabel("Product Category")
# plt.ylabel("Revenue (₹)")
# plt.xticks(rotation=45)
# plt.tight_layout()
# plt.savefig("outputs/graphs/category_revenue.png")
# plt.show()
# print("Product category graph saved successfully!")


#  Monthly Revenue Trend
# plt.figure(figsize=(10, 5))
# monthly_sales.plot(kind="line", marker="o")
# plt.title("Monthly Revenue Trend")
# plt.xlabel("Month")
# plt.ylabel("Revenue (₹)")
# plt.xticks(rotation=45)
# plt.grid(True)
# plt.tight_layout()
# plt.savefig("outputs/graphs/monthly_revenue.png")
# plt.show()
# print("Monthly revenue graph saved successfully!")



#  Order Status Distribution
# plt.figure(figsize=(8, 6))
# status_counts = df["Order_Status"].value_counts()
# plt.pie(
#     status_counts,
#     labels=status_counts.index,
#     autopct="%1.1f%%",
#     startangle=90
# )
# plt.title("Order Status Distribution")
# plt.tight_layout()
# plt.savefig("outputs/graphs/order_status.png")
# plt.show()
# print("Order status graph saved successfully!")



# Customer Segment Revenue
# plt.figure(figsize=(8, 5))
# segment_sales.plot(kind="bar")
# plt.title("Revenue by Customer Segment")
# plt.xlabel("Customer Segment")
# plt.ylabel("Revenue (₹)")
# plt.xticks(rotation=0)
# plt.tight_layout()
# plt.savefig("outputs/graphs/customer_segment.png")
# plt.show()
# print("Customer segment graph saved successfully!")


# # Graph 6: Delivery Days vs Customer Rating
plt.figure(figsize=(8, 5))
delivery_rating.plot(kind="line", marker="o")
plt.title("Delivery Days vs Customer Rating")
plt.xlabel("Delivery Days")
plt.ylabel("Average Customer Rating")
plt.xticks(delivery_rating.index)
plt.grid(True)
plt.tight_layout()
plt.savefig("outputs/graphs/delivery_rating.png")
plt.show()
print("Delivery rating graph saved successfully!")