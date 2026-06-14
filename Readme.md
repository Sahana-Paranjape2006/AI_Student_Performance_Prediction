# AI Student Performance Prediction System

## Project Overview

The AI Student Performance Prediction System is a Machine Learning project that predicts a student's final marks based on academic and lifestyle factors.

The system uses Machine Learning algorithms to learn patterns from student data and predict performance for new students.

## Features

- Predicts final marks using Machine Learning
- Compares multiple ML algorithms
- Analyzes important factors affecting student performance
- Provides a user-friendly web interface using Streamlit
- Gives performance level and recommendations

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Joblib
- Streamlit

## Dataset Features

The model uses the following input parameters:

- Study Hours
- Attendance Percentage
- Previous Marks
- Assignment Score
- Sleep Hours

## Machine Learning Models Used

The following models were trained and compared:

1. Linear Regression
2. Decision Tree Regression
3. Random Forest Regression

## Model Performance

The best performing model was:

### Linear Regression

Performance:

- R² Score: 0.97
- Mean Absolute Error: 1.2 marks

## Feature Importance Analysis

The factors affecting student performance according to the model:

1. Attendance
2. Assignment Score
3. Study Hours
4. Previous Marks
5. Sleep Hours

## Project Structure


```text
AI_Student_Performance_Prediction

├── dataset
│   └── student_performance.csv
│
├── models
│   └── student_performance_model.pkl
│
├── visualization
│   ├── study_hours_vs_marks.png
│   ├── model_comparison.png
│   └── feature_importance.png
│
├── notebooks
│
├── main.py
├── predict.py
├── app.py
├── model_comparison.py
├── feature_importance.py
├── requirements.txt
└── README.md
```

## Installation

Install required libraries:

```bash
pip install -r requirements.txt
```
## How to Run

Start the Streamlit application:

```bash
streamlit run app.py
```

The application will open in the browser where users can enter student details and get predicted final marks.

## Output

The system provides:

- Predicted final marks
- Performance level
- Recommendations for improvement
- Feature importance visualization

## Future Improvements

- Use a larger real-world student dataset
- Add more Machine Learning algorithms
- Improve prediction accuracy
- Deploy the application online

## Conclusion

This project demonstrates how Machine Learning can be used to analyze student data and predict academic performance using data-driven approaches.
