import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score, mean_absolute_error

# Load dataset
data = pd.read_csv("dataset.csv")

# Features and Target
X = data[["Hours_Studied", "Attendance", "Previous_Marks"]]
y = data["Final_Marks"]

# Train Linear Regression Model
model = LinearRegression()
model.fit(X, y)

# User Input
print("\n========== Student Performance Prediction ==========\n")

hours = float(input("Enter Hours Studied: "))
attendance = float(input("Enter Attendance (%): "))
previous = float(input("Enter Previous Marks: "))

# Prediction
predicted_marks = model.predict([[hours, attendance, previous]])[0]

# Grade Calculation
if predicted_marks >= 90:
    grade = "A+"
elif predicted_marks >= 80:
    grade = "A"
elif predicted_marks >= 70:
    grade = "B"
elif predicted_marks >= 60:
    grade = "C"
elif predicted_marks >= 50:
    grade = "D"
else:
    grade = "F"

# Performance Status
if predicted_marks >= 75:
    status = "Excellent"
elif predicted_marks >= 60:
    status = "Good"
else:
    status = "Needs Improvement"

# Display Results
print("\n========== Prediction Result ==========")
print(f"Predicted Final Marks : {predicted_marks:.2f}")
print(f"Predicted Grade       : {grade}")
print(f"Performance Status    : {status}")

# Model Evaluation
predictions = model.predict(X)

r2 = r2_score(y, predictions)
mae = mean_absolute_error(y, predictions)

print("\n========== Model Performance ==========")
print(f"R² Score             : {r2:.3f}")
print(f"Mean Absolute Error  : {mae:.3f}")

# Save Prediction History
new_prediction = pd.DataFrame({
    "Hours_Studied": [hours],
    "Attendance": [attendance],
    "Previous_Marks": [previous],
    "Predicted_Final_Marks": [round(predicted_marks, 2)],
    "Grade": [grade],
    "Performance": [status]
})

try:
    history = pd.read_csv("prediction_history.csv")
    history = pd.concat([history, new_prediction], ignore_index=True)
except FileNotFoundError:
    history = new_prediction

history.to_csv("prediction_history.csv", index=False)

# Graph
plt.figure(figsize=(8,5))
plt.scatter(data["Hours_Studied"], data["Final_Marks"], color="blue", label="Students")
plt.xlabel("Hours Studied")
plt.ylabel("Final Marks")
plt.title("Student Performance Prediction using Linear Regression")
plt.grid(True)
plt.legend()

plt.savefig("student_performance_graph.png")
plt.show()

print("\nPrediction saved successfully!")
print("Graph saved as student_performance_graph.png")