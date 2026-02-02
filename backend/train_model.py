import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder, PolynomialFeatures
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score
import joblib
import os

# Load dataset
data = pd.read_csv("ds_salaries.csv")

# Rename columns to match your project
data = data.rename(columns={
    "experience_level": "years_experience",
    "employee_residence": "country",
    "employment_type": "employment_type",
    "remote_ratio": "remote_ratio",
    "company_size": "company_size",
    "salary_in_usd": "salary"
})

# Convert experience level to numeric years
experience_map = {
    "EN": 1,   # Entry level
    "MI": 3,   # Mid level
    "SE": 6,   # Senior
    "EX": 12   # Executive
}

data["years_experience"] = data["years_experience"].map(experience_map)
# Features & Target
X = data.drop("salary", axis=1)
y = data["salary"]

numeric_features = ["years_experience", "remote_ratio"]
categorical_features = ["country", "employment_type", "company_size"]

# Preprocessing
numeric_transformer = Pipeline([
    ("poly", PolynomialFeatures(degree=3, include_bias=False))
])

categorical_transformer = OneHotEncoder(handle_unknown="ignore")

preprocessor = ColumnTransformer(
    transformers=[
        ("num", numeric_transformer, numeric_features),
        ("cat", categorical_transformer, categorical_features),
    ]
)

# Polynomial Regression Model
model = LinearRegression()

pipeline = Pipeline(
    steps=[
        ("preprocessor", preprocessor),
        ("model", model)
    ]
)

# Split Data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train Model
pipeline.fit(X_train, y_train)

# Evaluate
y_pred = pipeline.predict(X_test)
print("MAE:", mean_absolute_error(y_test, y_pred))
print("R² Score:", r2_score(y_test, y_pred))

# Save model
os.makedirs("models", exist_ok=True)
joblib.dump(pipeline, "models/salary_model.pkl")

print("Model saved as salary_model.pkl")
