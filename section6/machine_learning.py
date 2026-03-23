import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler


df = pd.read_csv("student_ml_data.csv")

print("Dataset:")
print(df.head())

# Data preprocessing
X = df.drop(columns=["student_name", "passed"])
y = df["passed"]

numeric_features = ["attendance", "study_hours", "assignment_score", "previous_score"]
categorical_features = ["subject"]

numeric_transformer = Pipeline(
    steps=[
        ("imputer", SimpleImputer(strategy="mean")),
        ("scaler", StandardScaler()),
    ]
)

categorical_transformer = Pipeline(
    steps=[
        ("imputer", SimpleImputer(strategy="most_frequent")),
        ("onehot", OneHotEncoder(handle_unknown="ignore")),
    ]
)

preprocessor = ColumnTransformer(
    transformers=[
        ("num", numeric_transformer, numeric_features),
        ("cat", categorical_transformer, categorical_features),
    ]
)

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42, stratify=y
)

# Pipeline + model
model = Pipeline(
    steps=[
        ("preprocessor", preprocessor),
        ("classifier", LogisticRegression()),
    ]
)

# Train model
model.fit(X_train, y_train)

# Evaluate model
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)

print("\nAccuracy:")
print(f"{accuracy:.2f}")

print("\nClassification Report:")
print(classification_report(y_test, y_pred))

print("\nPrediction Output:")
prediction_output = X_test.copy()
prediction_output["actual_passed"] = y_test.values
prediction_output["predicted_passed"] = y_pred
print(prediction_output.head())

# Example custom prediction
new_student = pd.DataFrame(
    [
        {
            "subject": "Science",
            "attendance": 90,
            "study_hours": 3.7,
            "assignment_score": 85,
            "previous_score": 83,
        }
    ]
)

new_prediction = model.predict(new_student)[0]

print("\nNew Student Prediction:")
if new_prediction == 1:
    print("The model predicts that the student will pass.")
else:
    print("The model predicts that the student will fail.")
