import pandas as pd

# Create data
data = {
    "id": [1, 2, 3, 4, 5],
    "name": ["Laptop", "Mouse", "Keyboard", "Monitor", "Headphone"],
    "price": [1000, 50, 120, 300, 80],
    "quantity": [5, 20, 10, 7, 15]
}

# Create DataFrame
df = pd.DataFrame(data)

# Add new column
df["total"] = df["price"] * df["quantity"]

# Save to CSV
df.to_csv("products.csv", index=False)

print("Data saved to products.csv")

# Read CSV file
products = pd.read_csv("products.csv")

# Display all products
print("\n=== ALL PRODUCTS ===")
print(products)

# Display products with price > 100
print("\n=== PRODUCTS WITH PRICE > 100 ===")
print(products[products["price"] > 100])

# Calculate total inventory value
inventory_value = (products["price"] * products["quantity"]).sum()

print("\n=== TOTAL INVENTORY VALUE ===")
print(inventory_value)