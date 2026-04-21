import pandas as pd
import numpy as np

def generate_dataset(n):
    data = []
    
    for _ in range(n):
        gas = np.random.uniform(100, 1000)
        temp = np.random.uniform(10, 45)
        humidity = np.random.uniform(20, 90)
        
        # Freshness score logic (based on your project idea)
        freshness = 100 - (0.05 * gas + 0.8 * temp + 0.3 * humidity)
        freshness = max(0, min(100, freshness))
        
        # Shelf life (in hours)
        shelf_life = (freshness / 100) * np.random.uniform(24, 120)
        
        data.append([gas, temp, humidity, freshness, shelf_life])
    
    return pd.DataFrame(data, columns=[
        "gas_level", "temperature", "humidity",
        "freshness_score", "shelf_life_hours"
    ])

# Generate datasets
for i in range(1, 4):
    df = generate_dataset(1000)
    df.to_csv(f"train_dataset_{i}.csv", index=False)

for i in range(1, 3):
    df = generate_dataset(1000)
    df.to_csv(f"test_dataset_{i}.csv", index=False)

print("Datasets created successfully!")