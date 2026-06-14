import joblib
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor

from sklearn.metrics import mean_absolute_error, r2_score


# Load dataset
data = pd.read_csv("dataset/student_performance.csv")


# Features and target

X = data[
    [
        "Study_Hours",
        "Attendance",
        "Previous_Marks",
        "Assignments_Score",
        "Sleep_Hours"
    ]
]

Y = data["Final_Marks"]


# Split data

X_train, X_test, Y_train, Y_test = train_test_split(
    X,
    Y,
    test_size=0.2,
    random_state=42
)


# Create models

models = {
    "Linear Regression": LinearRegression(),
    "Decision Tree": DecisionTreeRegressor(random_state=42),
    "Random Forest": RandomForestRegressor(random_state=42)
}


# Train and compare models

for name, model in models.items():

    model.fit(X_train, Y_train)
    # Save trained model

    joblib.dump(model, "models/student_performance_model.pkl")

    print("Model saved successfully!")

    predictions = model.predict(X_test)

    mae = mean_absolute_error(Y_test, predictions)
    r2 = r2_score(Y_test, predictions)

    print("\nModel:", name)
    print("MAE:", mae)
    print("R2 Score:", r2)