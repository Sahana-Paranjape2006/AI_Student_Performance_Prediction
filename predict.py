import joblib
import pandas as pd


# Load trained model

model = joblib.load("models/student_performance_model.pkl")


# Get student details

study_hours = float(input("Enter study hours: "))
attendance = float(input("Enter attendance percentage: "))
previous_marks = float(input("Enter previous marks: "))
assignment_score = float(input("Enter assignment score: "))
sleep_hours = float(input("Enter sleep hours: "))


# Create input data

student_data = pd.DataFrame(
    [[
        study_hours,
        attendance,
        previous_marks,
        assignment_score,
        sleep_hours
    ]],
    columns=[
        "Study_Hours",
        "Attendance",
        "Previous_Marks",
        "Assignments_Score",
        "Sleep_Hours"
    ]
)


# Prediction

prediction = model.predict(student_data)


marks = prediction[0]

print("\nPredicted Final Marks:", round(marks, 2))


# Performance category

if marks >= 85:
    print("Performance Level: Excellent")
    print("Recommendation: Keep maintaining your current study pattern.")

elif marks >= 70:
    print("Performance Level: Good")
    print("Recommendation: Improve study hours and assignment performance.")

elif marks >= 50:
    print("Performance Level: Average")
    print("Recommendation: Increase attendance and focus on regular practice.")

else:
    print("Performance Level: Needs Improvement")
    print("Recommendation: Improve all academic factors.")