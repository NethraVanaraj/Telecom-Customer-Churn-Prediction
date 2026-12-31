# Telecom Customer Churn Prediction

## Project Overview

Customer churn occurs when a customer stops using a company's services. In the telecommunications industry, customer churn can affect revenue and increase customer acquisition costs.

This project uses machine learning to predict whether a customer is likely to leave a telecom service based on historical customer information and service usage patterns.

The project was developed as part of the ACE AI & ML Workshop.

## Problem Statement

To build a classification model that predicts customer churn and identifies the important factors associated with customers leaving a telecom service.

## Project Objectives

- Understand and explore the customer churn dataset.
- Identify missing values, duplicates and potential outliers.
- Perform data cleaning and preprocessing.
- Analyse customer behaviour using visualisations.
- Train and compare classification models.
- Evaluate model performance using appropriate metrics.
- Identify important features influencing customer churn.
- Save the trained model for future predictions.

## Dataset

The project uses the Iranian Churn Dataset from the UCI Machine Learning Repository.

- Dataset: Iranian Churn Dataset
- Records: 3,150
- Target variable: Churn
- Problem type: Binary Classification
- Churn = 1: Customer leaves the service
- Churn = 0: Customer does not leave the service

Dataset source:
https://archive.ics.uci.edu/dataset/563/iranian+churn+dataset

## Project Workflow

1. Dataset collection
2. Data understanding
3. Data cleaning and preprocessing
4. Exploratory Data Analysis (EDA)
5. Feature selection and engineering
6. Model training and comparison
7. Model evaluation
8. Feature importance analysis
9. Model saving and reuse

## Technologies Used

- Python
- Jupyter Notebook
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Joblib
- GitHub

## Repository Structure

```text
Telecom-Customer-Churn-Prediction/
│
├── Telecom_Customer_Churn_Prediction.ipynb
├── churn_prediction_model.joblib
├── README.md
├── dataset/
└── images/
```

## Data Preprocessing

The preprocessing stage includes:

- Inspecting the dataset structure and data types.
- Checking missing values and removing 300 duplicate records.
- Examining potential outliers.
- Separating input features from the target variable.
- Examining potential data leakage.
- Preparing features for machine learning.

## Exploratory Data Analysis

Exploratory Data Analysis is performed to understand customer behaviour and relationships between variables.

The analysis includes:

- Dataset summary statistics.
- Customer churn distribution.
- Feature distributions.
- Correlation analysis.
- Relationships between service usage and churn.

## Model Training and Evaluation

Classification models are trained and compared using a separate test dataset.

The evaluation considers:

- Precision
- Recall
- F1-score
- ROC-AUC
- Average Precision (AP)
- Confusion Matrix

The notebook contains the implementation and the corresponding evaluation outputs.

Recall is particularly relevant because a false negative represents a customer who is likely to churn but is not identified by the model.

## Feature Importance

Feature importance analysis helps identify which customer attributes contribute most to the model's predictions.

These findings can support customer retention strategies such as:

- Improving customer support.
- Investigating service quality issues.
- Identifying customers who may benefit from retention offers.
- Reviewing customer usage and service experience.

## Model Saving

The trained model is saved using Joblib as:

`churn_prediction_model.joblib`

This allows the trained model to be loaded for future predictions using the same feature preparation process.

## Project Screenshots

The images folder contains selected outputs from the notebook, including data exploration, model evaluation and feature importance visualisations.

## Visualisation Results

### Customer Churn Distribution
![Churn Distribution](images/churn_distribution.png)

### Correlation Heatmap
![Correlation Heatmap](images/correlation_heatmap.png)

### Model Comparison
![Model Comparison](images/model_comparison.png)

### Confusion Matrix
![Confusion Matrix](images/confusion_matrix.png)

### Feature Importance
![Feature Importance](images/feature_importance.png)

## How to Run the Project

1. Download or clone this repository.
2. Install Python and the required libraries.
3. The notebook downloads the dataset using ucimlrepo; internet is required
4. Open the Jupyter Notebook.
5. Run the cells in order.
6. Review the visualisations and model evaluation results.

## Project Explanation Video

[Watch the Project Explanation Video](https://drive.google.com/file/d/1nZ5VIE_EUJFzkslwxhV7bL2YHZPOB6x4/view?usp=drive_link)

## Conclusion

This project demonstrates the application of machine learning to customer churn prediction, from data preparation and exploratory analysis to model evaluation and interpretation.

The project also highlights the importance of avoiding data leakage, evaluating missed churn cases and understanding the factors associated with customer retention.

## References

- UCI Machine Learning Repository
- Scikit-learn Documentation
- Pandas Documentation
- Matplotlib Documentation
- Seaborn Documentation

## Workshop

ACE – AI & ML Workshop
