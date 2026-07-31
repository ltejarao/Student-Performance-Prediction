# Student Performance Prediction using Machine Learning

## Overview
This project predicts a student's final marks using the Linear Regression algorithm based on study-related factors.

## Features
- Predicts final marks using Machine Learning
- Uses Linear Regression
- Calculates predicted grade
- Displays model accuracy (R² Score and MAE)
- Generates a graph using Matplotlib
- Saves prediction history in a CSV file

## Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Scikit-learn

## Dataset
The dataset contains the following attributes:
- Hours Studied
- Attendance
- Previous Marks
- Final Marks

## Project Structure

```
Student-Performance-Prediction/
│── main.py
│── dataset.csv
│── requirements.txt
│── README.md
│── .gitignore
│── LICENSE
```

## Installation

1. Clone the repository:

```bash
git clone https://github.com/ltejarao/Student-Performance-Prediction.git
```

2. Install the required libraries:

```bash
pip install -r requirements.txt
```

3. Run the project:

```bash
python main.py
```

## Sample Output

```
========== Student Performance Prediction ==========

Enter Hours Studied: 6
Enter Attendance (%): 85
Enter Previous Marks: 70

Predicted Final Marks : 74.81
Predicted Grade       : B

Model Performance
R² Score             : 0.998
Mean Absolute Error  : 0.321
```

## Future Improvements
- Add a graphical user interface (GUI)
- Support larger datasets
- Compare multiple machine learning algorithms
- Deploy as a web application
## Output Graph

![Student Performance Graph](graph.png)

## Author

L. Tejarao