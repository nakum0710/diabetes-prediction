# 🩺 Diabetes Prediction using Machine Learning

A Machine Learning project that predicts whether a person is likely to have diabetes based on various medical parameters.

The project follows the complete ML pipeline from data preprocessing to deployment using Streamlit.

---

## 📌 Project Overview

This project uses the Pima Indians Diabetes Dataset to build a diabetes prediction model.

The workflow includes:

- Data Cleaning
- Exploratory Data Analysis (EDA)
- Feature Engineering
- Data Preprocessing
- Model Training
- Hyperparameter Tuning
- Model Evaluation
- Model Deployment using Streamlit

---

## 📊 Dataset Features

The model uses the following medical parameters:

- Pregnancies
- Glucose
- Blood Pressure
- Skin Thickness
- Insulin
- BMI
- Diabetes Pedigree Function
- Age

Target:

- Outcome
  - 0 → Non-Diabetic
  - 1 → Diabetic

---

## 🔍 Exploratory Data Analysis

EDA includes:

- Dataset overview
- Distribution plots
- Target variable analysis
- Feature distributions
- Missing value analysis
- Correlation analysis

---

## 🧹 Data Preprocessing

Performed preprocessing includes:

- Replacing invalid zero values
- Median imputation
- Handling missing values
- Feature engineering
- Train-Test Split

---

## 🤖 Machine Learning Model

Algorithm used:

- Logistic Regrssion
- K Nearest Neighbours
- SVM
- Naive Bayes
- Decision Tree
- Random Forest Classifier
- Gradient Boosting Classifier
- XGB Classifier

Hyperparameter tuning performed to improve model performance.

---

## 📈 Model Performance

Approximate Results of best model - random Forest Classifier:

| Metric | Score |
|---------|-------|
| Accuracy | ~76% |
| F1 Score | ~72% |
| Train Accuracy | ~82% |
| Test Accuracy | ~76% |

---

## 💻 Streamlit Web Application

The application allows users to enter patient information and predicts:

- Diabetes Probability
- High Risk / Low Risk Result

Input Features:

- Age
- BMI
- Pregnancies
- Glucose
- Blood Pressure
- Skin Thickness
- Insulin
- Diabetes Pedigree Function

---

## 🛠 Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Joblib
- Streamlit

---

## ▶️ Installation

Clone the repository

```bash
git clone https://github.com/yourusername/diabetes-prediction-ml.git
