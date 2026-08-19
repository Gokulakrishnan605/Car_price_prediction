# ============================================================
# CAR PRICE PREDICTION USING MACHINE LEARNING
# ============================================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from io import StringIO
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score


# ============================================================
# 1. CREATE SAMPLE CAR DATASET
# ============================================================

data = """Brand,Year,Horsepower,Mileage,Engine_Size,Km_Driven,Fuel,Transmission,Owners,Brand_Goodwill,Price
Maruti,2020,90,22,1.2,45000,Petrol,Manual,1,7.5,550000
Hyundai,2021,120,20,1.2,30000,Petrol,Manual,1,8.0,750000
Toyota,2022,150,18,1.5,25000,Petrol,Automatic,1,9.0,1250000
Honda,2020,120,18,1.5,40000,Petrol,Manual,1,8.5,850000
Tata,2023,110,20,1.2,15000,Petrol,Manual,1,8.0,800000
Kia,2022,140,17,1.5,22000,Diesel,Automatic,1,8.5,1150000
BMW,2021,250,12,2.0,30000,Petrol,Automatic,1,9.5,4200000
Mercedes,2022,255,11,2.0,18000,Petrol,Automatic,1,9.7,5500000
Audi,2020,190,13,2.0,35000,Diesel,Automatic,1,9.3,3800000
Ford,2019,100,18,1.5,55000,Diesel,Manual,2,7.0,500000
Volkswagen,2021,115,19,1.5,28000,Petrol,Manual,1,8.0,850000
Renault,2020,105,19,1.5,42000,Diesel,Manual,2,7.5,600000
Nissan,2019,100,17,1.5,50000,Petrol,Manual,2,7.0,550000
Mahindra,2022,130,16,2.0,25000,Diesel,Manual,1,8.0,1000000
MG,2023,145,15,1.5,12000,Petrol,Automatic,1,8.5,1250000
Skoda,2021,150,17,1.5,32000,Petrol,Automatic,1,8.5,1100000
Jeep,2020,175,14,2.0,40000,Diesel,Automatic,2,8.5,1800000
Volvo,2022,190,15,2.0,20000,Diesel,Automatic,1,9.2,3500000
Maruti,2018,75,24,1.0,70000,Petrol,Manual,2,7.5,400000
Hyundai,2019,100,21,1.2,50000,Petrol,Manual,2,8.0,600000
Toyota,2020,140,19,1.5,45000,Diesel,Manual,1,9.0,950000
Honda,2022,125,18,1.5,20000,Petrol,Automatic,1,8.5,1050000
Tata,2021,120,19,1.5,30000,Diesel,Manual,1,8.0,750000
Kia,2023,160,17,1.5,10000,Petrol,Automatic,1,8.5,1350000
BMW,2023,300,11,2.0,10000,Petrol,Automatic,1,9.5,6500000
Mercedes,2020,220,12,2.0,45000,Diesel,Automatic,2,9.7,4200000
Audi,2022,200,13,2.0,20000,Petrol,Automatic,1,9.3,4500000
Ford,2018,95,18,1.5,75000,Diesel,Manual,3,7.0,400000
Mahindra,2020,120,15,2.0,50000,Diesel,Manual,2,8.0,750000
MG,2021,140,16,1.5,35000,Petrol,Automatic,1,8.5,1050000"""

df = pd.read_csv(StringIO(data))


# ============================================================
# 2. DISPLAY DATASET
# ============================================================

print("\nCAR PRICE DATASET")
print("-----------------")
print(df.head())

print("\nDataset Shape:", df.shape)


# ============================================================
# 3. DATA PREPROCESSING
# ============================================================

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Remove missing values
df = df.dropna()


# ============================================================
# 4. FEATURE ENGINEERING
# ============================================================

# Calculate age of car
df["Car_Age"] = 2026 - df["Year"]

print("\nNew Feature Added: Car_Age")


# ============================================================
# 5. SEPARATE INPUT AND TARGET
# ============================================================

X = df.drop("Price", axis=1)
y = df["Price"]


# ============================================================
# 6. ENCODE CATEGORICAL FEATURES
# ============================================================

categorical_columns = X.select_dtypes(
    include=["object"]
).columns

preprocessor = ColumnTransformer(
    transformers=[
        (
            "categorical",
            OneHotEncoder(handle_unknown="ignore"),
            categorical_columns
        )
    ],
    remainder="passthrough"
)

X = preprocessor.fit_transform(X)


# ============================================================
# 7. SPLIT DATA INTO TRAINING AND TESTING
# ============================================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

print("\nTraining Data:", X_train.shape)
print("Testing Data:", X_test.shape)


# ============================================================
# 8. CREATE MACHINE LEARNING MODEL
# ============================================================

model = RandomForestRegressor(
    n_estimators=200,
    random_state=42
)


# ============================================================
# 9. TRAIN MODEL
# ============================================================

model.fit(X_train, y_train)

print("\nModel Training Completed!")


# ============================================================
# 10. PREDICT CAR PRICES
# ============================================================

y_pred = model.predict(X_test)


# ============================================================
# 11. MODEL EVALUATION
# ============================================================

mae = mean_absolute_error(y_test, y_pred)

rmse = np.sqrt(
    mean_squared_error(y_test, y_pred)
)

r2 = r2_score(y_test, y_pred)

print("\nMODEL PERFORMANCE")
print("-----------------")
print("Mean Absolute Error :", round(mae, 2))
print("Root Mean Squared Error :", round(rmse, 2))
print("R2 Score :", round(r2, 2))


# ============================================================
# 12. ACTUAL VS PREDICTED PRICES
# ============================================================

results = pd.DataFrame({
    "Actual Price": y_test.values,
    "Predicted Price": y_pred.round(2)
})

print("\nACTUAL VS PREDICTED")
print("-------------------")
print(results)


# ============================================================
# 13. GRAPH
# ============================================================

plt.figure(figsize=(8, 6))

plt.scatter(
    y_test,
    y_pred,
    alpha=0.7
)

plt.xlabel("Actual Car Price")
plt.ylabel("Predicted Car Price")
plt.title("Actual vs Predicted Car Prices")

plt.grid(True)

plt.show()


# ============================================================
# 14. PREDICT PRICE FOR A NEW CAR
# ============================================================

new_car = pd.DataFrame({
    "Brand": ["Toyota"],
    "Year": [2023],
    "Horsepower": [150],
    "Mileage": [18],
    "Engine_Size": [1.5],
    "Km_Driven": [20000],
    "Fuel": ["Petrol"],
    "Transmission": ["Automatic"],
    "Owners": [1],
    "Brand_Goodwill": [9.0]
})

# Feature engineering
new_car["Car_Age"] = 2026 - new_car["Year"]

# Preprocess new car
new_car_processed = preprocessor.transform(new_car)

# Predict
predicted_price = model.predict(new_car_processed)[0]

print("\nNEW CAR PRICE PREDICTION")
print("-----------------------")
print("Brand:", new_car["Brand"].iloc[0])
print("Predicted Price: ₹", round(predicted_price, 2))
