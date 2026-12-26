import pandas as pd
from sklearn.ensemble import RandomForestClassifier

df = pd.read_csv("weather.csv", index_col="date", parse_dates=True)
df = df.replace(-999, float("nan"))

tomorrow = df["PRECTOTCORR"].shift(-1)
df["month"] = df.index.month
df["rain_tomorrow"] = (tomorrow >= 1).astype(int)
df = df[tomorrow.notna()].dropna()

train = df.loc[:"2022-12-31"]
test = df.loc["2023-01-01":]

X_train = train.drop(columns="rain_tomorrow")
y_train = train["rain_tomorrow"]
X_test = test.drop(columns="rain_tomorrow")
y_test = test["rain_tomorrow"]

model = RandomForestClassifier(n_estimators=200, random_state=42)
model.fit(X_train, y_train)

print("Training days:", len(train))
print("Testing days:", len(test))
print("Model trained!")