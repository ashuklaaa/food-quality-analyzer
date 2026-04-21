import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
import joblib

# Load datasets
df1 = pd.read_csv("../data/train_dataset_1.csv")
df2 = pd.read_csv("../data/train_dataset_2.csv")
df3 = pd.read_csv("../data/train_dataset_3.csv")

df = pd.concat([df1, df2, df3], ignore_index=True)

X = df[["gas_level", "temperature", "humidity"]]
y = df["shelf_life_hours"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

model = LinearRegression()
model.fit(X_train, y_train)

joblib.dump(model, "model.pkl")

print("Model trained and saved!")