import pandas as pd
import matplotlib.pyplot as plt

from sklearn.ensemble import RandomForestRegressor


# Load dataset

data = pd.read_csv("dataset/student_performance.csv")


# Input features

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


# Train Random Forest

model = RandomForestRegressor(random_state=42)

model.fit(X, Y)


# Get feature importance

importance = model.feature_importances_


# Create dataframe

feature_data = pd.DataFrame(
    {
        "Feature": X.columns,
        "Importance": importance
    }
)


print(feature_data)


# Plot graph

plt.figure(figsize=(8,5))

plt.bar(
    feature_data["Feature"],
    feature_data["Importance"]
)

plt.title("Feature Importance in Student Performance Prediction")
plt.xlabel("Features")
plt.ylabel("Importance")

plt.xticks(rotation=45)

plt.savefig("visualization/feature_importance.png")

plt.show()