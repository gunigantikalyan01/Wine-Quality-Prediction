# 🍷 Wine Quality Prediction Using Machine Learning

## 📌 Project Overview

The **Wine Quality Prediction** project is a Machine Learning-based application that predicts the quality of wine based on its physicochemical properties.

The project uses a **K-Nearest Neighbors (KNN)** classification algorithm to analyze different chemical characteristics of wine and predict its quality score.

The main objective is to build a Machine Learning model that helps estimate wine quality using chemical properties such as acidity, alcohol, density, pH, sulphates, and other factors.

## 🎯 Project Objectives

- Analyze the Wine Quality dataset.
- Understand the relationship between chemical properties and wine quality.
- Build a Machine Learning classification model.
- Predict wine quality based on 11 input parameters.
- Develop a web application using Flask, HTML, and CSS.

## 📂 Dataset Information

**Dataset:** WineQT.csv

- Total Records: 1,143
- Input Features: 11
- Target Variable: `quality`
- Dataset Type: Classification

### Input Features

| No. | Feature Name |
|---|---|
| 1 | Fixed Acidity |
| 2 | Volatile Acidity |
| 3 | Citric Acid |
| 4 | Residual Sugar |
| 5 | Chlorides |
| 6 | Free Sulfur Dioxide |
| 7 | Total Sulfur Dioxide |
| 8 | Density |
| 9 | pH |
| 10 | Sulphates |
| 11 | Alcohol |

**Target Variable:** `quality`

The target variable represents the wine quality score.

## 🤖 Machine Learning Algorithm

**Algorithm:** K-Nearest Neighbors (KNN)

KNN is a supervised Machine Learning algorithm used for classification and regression problems.

In this project, KNN predicts wine quality by comparing the input chemical properties with similar records in the training dataset.

**Model Parameters:**
- Algorithm: K-Nearest Neighbors
- Number of Neighbors (K): 36
- Model File: `Wine_quality.pkl`

## 📊 Model Performance

| Evaluation Metric | Result |
|---|---|
| Algorithm | KNN Classifier |
| Model Accuracy | **62%** |
| Number of Neighbors | 36 |

**Accuracy:** The trained model achieved 62% accuracy on the evaluation performed.

## 🛠️ Technologies Used

- **Python** – Programming Language
- **Pandas** – Data Manipulation
- **NumPy** – Numerical Operations
- **Scikit-learn** – Machine Learning
- **Flask** – Backend Development
- **HTML** – Frontend Structure
- **CSS** – Frontend Styling
- **Pickle** – Model Serialization

## 💻 Web Application Features

- Attractive and user-friendly interface.
- Wine-themed frontend design.
- Input form for 11 chemical properties.
- Machine Learning-based wine quality prediction.
- Flask backend integration.
- Displays the predicted wine quality score.

## 🔄 Project Workflow

1. Collect the Wine Quality dataset.
2. Perform data preprocessing.
3. Select input features and target variable.
4. Train the KNN classification model.
5. Evaluate model performance.
6. Save the trained model using Pickle.
7. Develop the frontend using HTML and CSS.
8. Connect the frontend and model using Flask.
9. Display the predicted wine quality.

## 🚀 Future Improvements

- Improve model accuracy through hyperparameter tuning.
- Compare KNN with Random Forest, Decision Tree, and other algorithms.
- Implement feature scaling and feature selection experiments.
- Improve the frontend with additional visualizations.
- Deploy the application online.

## 👨‍💻 Author

**Guniganti Kalyan**

Aspiring Data Scientist | Machine Learning Enthusiast | AI Engineer

## ⭐ Conclusion

This project demonstrates how Machine Learning can be used to predict wine quality based on chemical properties.

Using the K-Nearest Neighbors algorithm, the model achieved **62% accuracy**. The project also demonstrates the integration of a trained Machine Learning model with a Flask web application.

---

⭐ If you find this project useful, don't forget to give it a star!
