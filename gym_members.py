
import pandas as pd

gym = pd.DataFrame({
    "member_id": [101, 102, 103, 104, 105, 106, 107, 108],
    "age": [22, 25, 30, 28, 24, 35, 27, 29],
    "visits_per_week": [3, None, 5, 2, None, 4, 3, 5],
    "plan": ["Basic", "Premium", "Basic", "Premium", "Basic", "Premium", "Basic", "Premium"],
    "renewed": [1, 1, 0, 1, 0, 1, 0, 1]
})

print("Original DataFrame:")
print(gym)

print("\nMissing values:")
print(gym.isnull().sum())

gym["visits_per_week"] = gym["visits_per_week"].fillna(
    gym["visits_per_week"].median()
)

gym = gym.drop_duplicates()

print("\nShape after removing duplicates:")
print(gym.shape)

gym["plan"] = gym["plan"].map({"Basic": 0, "Premium": 1})

X = gym.drop("renewed", axis=1)
y = gym["renewed"]

print("\nShape of X:", X.shape)
print("Shape of y:", y.shape)

print("\nFirst two rows of X:")
print(X.head(2))

print("\nRenewed and non-renewed members:")
print(gym["renewed"].value_counts())