import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv("weather.csv", index_col="date", parse_dates=True)

print(df.describe().round(1))
print("Missing values:", (df == -999).sum().sum())

rained = df["PRECTOTCORR"] >= 1
print("Rainy days (%):", round(rained.mean() * 100, 1))

monthly = df["PRECTOTCORR"].groupby(df.index.month).mean()
monthly.plot(kind="bar")
plt.title("Average daily rainfall by month")
plt.xlabel("Month")
plt.ylabel("mm per day")
plt.tight_layout()
plt.savefig("monthly_rain.png")