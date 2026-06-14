import matplotlib.pyplot as plt


# Model performance values from Step 6

models = [
    "Linear Regression",
    "Decision Tree",
    "Random Forest"
]

r2_scores = [
    0.97,
    0.664,
    0.93
]


# Create graph

plt.figure(figsize=(8,5))

plt.bar(models, r2_scores)

plt.title("Comparison of Machine Learning Models")
plt.xlabel("Models")
plt.ylabel("R2 Score")

plt.ylim(0,1)

plt.savefig("visualization/model_comparison.png")

plt.show()