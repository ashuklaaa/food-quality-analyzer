import pandas as pd
import joblib

# Load model
model = joblib.load("shelf_life_model.pkl")

# Load test data
test = pd.read_csv("test_dataset_1.csv")

X_test = test[["gas_level", "temperature", "humidity"]]

# Predictions
predictions = model.predict(X_test)

test["predicted_shelf_life"] = predictions

print(test.head())