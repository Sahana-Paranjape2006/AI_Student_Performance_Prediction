import streamlit as st
import pandas as pd
import joblib


# Load trained model

model = joblib.load("models/student_performance_model.pkl")


# Page title

st.title("AI Student Performance Prediction System")

st.write("Enter student details to predict final marks")

st.subheader("Model Performance")

st.write("Model Used: Linear Regression")
st.write("R² Score: 0.97")
st.write("Mean Absolute Error: 1.2 marks")

st.subheader("Important Factors Affecting Performance")

feature_importance = pd.DataFrame(
    {
        "Feature": [
            "Study Hours",
            "Attendance",
            "Previous Marks",
            "Assignment Score",
            "Sleep Hours"
        ],
        "Importance": [
            0.209255,
            0.259787,
            0.192801,
            0.240966,
            0.097190
        ]
    }
)

st.bar_chart(
    feature_importance.set_index("Feature")
)


# Input fields

study_hours = st.number_input(
    "Study Hours",
    min_value=0.0,
    max_value=24.0,
    value=5.0
)

attendance = st.number_input(
    "Attendance Percentage",
    min_value=0.0,
    max_value=100.0,
    value=75.0
)

previous_marks = st.number_input(
    "Previous Marks",
    min_value=0.0,
    max_value=100.0,
    value=70.0
)

assignment_score = st.number_input(
    "Assignment Score",
    min_value=0.0,
    max_value=100.0,
    value=70.0
)

sleep_hours = st.number_input(
    "Sleep Hours",
    min_value=0.0,
    max_value=24.0,
    value=7.0
)


# Prediction

if st.button("Predict"):

    input_data = pd.DataFrame(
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


    prediction = model.predict(input_data)

    marks = prediction[0]


    st.success(
        f"Predicted Final Marks: {round(marks, 2)}"
    )


    # Performance category

    if marks >= 85:
        st.info("Performance Level: Excellent")
        st.write("Recommendation: Maintain your current learning pattern.")

    elif marks >= 70:
        st.info("Performance Level: Good")
        st.write("Recommendation: Improve study hours and assignment performance.")

    elif marks >= 50:
        st.warning("Performance Level: Average")
        st.write("Recommendation: Focus on attendance and regular practice.")

    else:
        st.error("Performance Level: Needs Improvement")
        st.write("Recommendation: Increase study time and academic consistency.")