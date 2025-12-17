import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("Dataset .csv")

print(df.columns)

highest_votes = df.loc[df["Votes"].idxmax()]
lowest_votes = df.loc[df["Votes"].idxmin()]

print("Restaurant with Highest Votes:")
print("Name:", highest_votes["Restaurant Name"])
print("City:", highest_votes["City"])
print("Votes:", highest_votes["Votes"])
print()

print("Restaurant with Lowest Votes:")
print("Name:", lowest_votes["Restaurant Name"])
print("City:", lowest_votes["City"])
print("Votes:", lowest_votes["Votes"])
print()

correlation = df["Votes"].corr(df["Aggregate rating"])
print("Correlation between Votes and Rating:", correlation)

plt.scatter(df["Aggregate rating"], df["Votes"])
plt.xlabel("Aggregate rating")
plt.ylabel("Number of Votes")
plt.title("Votes vs Rating of Restaurants")
plt.show()