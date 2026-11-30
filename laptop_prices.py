
import pandas as pd

laptops = pd.DataFrame({
    "brand": ["Dell", "HP", "Lenovo", "Dell", "HP", "Lenovo", "Asus", "Asus"],
    "ram_gb": [8, 16, 8, 16, 8, 16, 16, 8],
    "price": [95, 140, 85, 150, 90, 135, 120, 80]
})

print("Shape:", laptops.shape)

print("\nLaptops with at least 16 GB RAM and price below 140:")
filtered = laptops[(laptops["ram_gb"] >= 16) & (laptops["price"] < 140)]
print(filtered)

print("\nAverage price by brand:")
average_price = laptops.groupby("brand")["price"].mean()
print(average_price.sort_values(ascending=False))

laptops["price_per_gb"] = (laptops["price"] / laptops["ram_gb"]).round(1)

print("\nTwo laptops with lowest price per GB of RAM:")
print(laptops.sort_values("price_per_gb").head(2))

print("\nDell laptops:")
print(laptops[laptops["brand"] == "Dell"])