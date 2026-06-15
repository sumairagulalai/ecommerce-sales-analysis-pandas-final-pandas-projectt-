import pandas as pd

data = {
    "Order_ID": [101, 102, 103, 104, 105, 106, 107, 108, 109, 110],
    "Customer": ["Ali", "Sara", "Ahmed", "Ayesha", "Usman",
                 "Hina", "Bilal", "Fatima", "Hamza", "Zara"],
    "City": ["Peshawar", "Lahore", "Islamabad", "Peshawar", "Karachi",
             "Lahore", "Islamabad", "Karachi", "Peshawar", "Lahore"],
    "Category": ["Electronics", "Clothing", "Electronics", "Shoes", "Clothing",
                 "Electronics", "Shoes", "Clothing", "Electronics", "Shoes"],
    "Product": ["Laptop", "Shirt", "Mobile", "Sneakers", "Jacket",
                "Tablet", "Boots", "Jeans", "Headphones", "Sandals"],
    "Quantity": [1, 3, 2, 1, 2, 1, 2, 4, 3, 2],
    "Price": [120000, 2500, 60000, 8000, 5000,
              45000, 7000, 3000, 4000, 2500]
}

df = pd.DataFrame(data)

df["Total_Amount"] = df["Quantity"] * df["Price"]

print("\nDataset:")
print(df)

print("\nTotal Revenue:")
print(df["Total_Amount"].sum())

print("\nAverage Order Value:")
print(df["Total_Amount"].mean())

print("\nOrders per City:")
print(df["City"].value_counts())

print("\nSales by Category:")
print(df.groupby("Category")["Total_Amount"].sum())

print("\nMost Sold Products:")
print(
    df.groupby("Product")["Quantity"]
    .sum()
    .sort_values(ascending=False)
)

print("\nCustomer Spending:")
print(
    df.groupby("Customer")["Total_Amount"]
    .sum()
    .sort_values(ascending=False)
)

print("\nRevenue by City:")
print(df.groupby("City")["Total_Amount"].sum())

print("\nOrders Above 20000:")
print(df[df["Total_Amount"] > 20000])

print("\nCategory Statistics:")
print(
    df.groupby("Category")["Total_Amount"]
    .agg(["sum", "mean", "max", "min"])
)

print("\nTop 5 Highest Orders:")
print(
    df.sort_values(
        by="Total_Amount",
        ascending=False
    ).head()
)