import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import OneHotEncoder
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
import joblib

df_train = pd.read_csv('train_energy_data.csv')
df_test = pd.read_csv('test_energy_data.csv')

features = ['Building Type', 'Square Footage', 'Number of Occupants', 
            'Appliances Used', 'Average Temperature', 'Day of Week']
target = 'Energy Consumption'

X_train = df_train[features]
y_train = df_train[target]
X_test = df_test[features]
y_test = df_test[target]

categorical_features = ['Building Type', 'Day of Week']
numeric_features = ['Square Footage', 'Number of Occupants', 'Appliances Used', 'Average Temperature']

preprocessor = ColumnTransformer(
    transformers=[
        ('cat', OneHotEncoder(handle_unknown="ignore"), categorical_features),
        ('num', 'passthrough', numeric_features)
    ]
)

pipeline = Pipeline([
    ('pre', preprocessor),
    ('reg', LinearRegression())
])

pipeline.fit(X_train, y_train)
y_pred = pipeline.predict(X_test)

mae = mean_absolute_error(y_test, y_pred)
rmse = np.sqrt(mean_squared_error(y_test, y_pred))
r2 = r2_score(y_test, y_pred)

print("\nLinear Regression Performance:")
print(f"MAE : {mae:.2f}")
print(f"RMSE : {rmse:.2f}")
print(f"R² : {r2:.3f}")

plt.figure(figsize=(10, 5))
plt.plot(y_test.values[:50], label="Actual", marker='o')
plt.plot(y_pred[:50], label="Linear Regression Pred", linestyle='--')
plt.legend()
plt.title("🔍 Linear Regression - First 50 Predictions")
plt.xlabel("Samples")
plt.ylabel("Energy Consumption (KWh)")
plt.grid(True)
plt.show()

joblib.dump(pipeline, "best_energy_model.pkl")