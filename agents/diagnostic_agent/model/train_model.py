import pandas as pd
from xgboost import XGBClassifier
import joblib

df = pd.read_csv("../../data/raw/heart.csv")

X = df.drop("target", axis=1)
y = df["target"]

model = XGBClassifier()
model.fit(X, y)

joblib.dump(model, "diagnostic_xgb.pkl")
print("Model saved!")
