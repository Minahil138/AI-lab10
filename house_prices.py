
import numpy as np
import pandas as pd

np.random.seed(3)

area = np.random.randint(800, 2501, size=30)
bedrooms = np.random.randint(1, 5, size=30)
noise = np.random.randint(-20, 21, size=30)

price = area // 20 + bedrooms * 8 + noise

houses = pd.DataFrame({
    "area": area,
    "bedrooms": bedrooms,
    "price": price
})

print("First three houses:")
print(houses.head(3))

print("\nCorrelation with price:")
print(houses.corr()["price"].round(2))

print("\nAverage price by bedrooms:")
print(houses.groupby("bedrooms")["price"].mean().round(1))

large_houses = houses[
    (houses["area"] > 2000) & (houses["bedrooms"] >= 3)
]

print("\nLarge houses (area > 2000, 3+ bedrooms):",
      large_houses.shape[0])

print("\nThree most expensive houses:")
expensive = houses.sort_values("price", ascending=False).head(3)
print(expensive)

X = houses[["area", "bedrooms"]]
y = houses["price"]

X_train = X.iloc[:24]
X_test = X.iloc[24:]

y_train = y.iloc[:24]
y_test = y.iloc[24:]

print("\nTraining and testing shapes:")
print("train:", X_train.shape, "test:", X_test.shape)

print("\nCheapest house:")
cheapest = houses.sort_values("price").head(1)
print(cheapest)
