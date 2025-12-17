import pandas as pd

df = pd.read_csv("Dataset .csv")

required_columns = [
    "Price range",
    "Has Online delivery",
    "Has Table booking"
]

for col in required_columns:
    if col not in df.columns:
        raise ValueError(f"Column '{col}' not found in dataset")

df["Online_Delivery"] = df["Has Online delivery"].apply(
    lambda x: 1 if str(x).strip().lower() == "yes" else 0
)

df["Table_Booking"] = df["Has Table booking"].apply(
    lambda x: 1 if str(x).strip().lower() == "yes" else 0
)

online_delivery_by_price = df.groupby("Price range")["Online_Delivery"].mean()
table_booking_by_price = df.groupby("Price range")["Table_Booking"].mean()

print("Average Online Delivery Availability by Price Range:")
print(online_delivery_by_price)
print()

print("Average Table Booking Availability by Price Range:")
print(table_booking_by_price)
print()

corr_online_delivery = df["Price range"].corr(df["Online_Delivery"])
corr_table_booking = df["Price range"].corr(df["Table_Booking"])

print("Correlation between Price Range and Online Delivery:", corr_online_delivery)
print("Correlation between Price Range and Table Booking:", corr_table_booking)
