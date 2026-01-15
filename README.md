# 📉 Customer Churn Prediction (Kaggle Dataset)

## 🔍 Problem Statement
Customer churn refers to customers leaving a service.  
The goal of this project is to **predict whether a customer will churn** based on demographic, account, and service usage data.

**Business Impact:**  
- Identify high-risk customers  
- Take proactive retention actions  
- Reduce revenue loss

---

## 📂 Dataset
- **Source:** Kaggle – *Telco Customer Churn Dataset*  
- **Target Variable:** `Churn` (Yes / No)  
- **Type:** Binary Classification  

---

## 🧠 Project Workflow (End-to-End)

### 1️⃣ Data Collection
- Raw CSV data downloaded from Kaggle.

### 2️⃣ Data Understanding (EDA)
- Explored feature distributions, correlations, and patterns  
- Visualized churn rate across customer segments using **Seaborn & Matplotlib**

### 3️⃣ Data Cleaning
- Handled missing values  
- Removed duplicates  
- Fixed incorrect data types  
- Treated outliers

### 4️⃣ Feature Engineering
- Encoded categorical variables  
- Created new derived features  
- Normalized numerical features

### 5️⃣ Feature Selection
- Removed irrelevant or highly correlated features  
- Retained only impactful features for model learning

### 6️⃣ Train–Test Split
- Split dataset into training and testing sets

### 7️⃣ Handling Class Imbalance
- Applied techniques such as SMOTE and class weights  

---

## 🤖 Models Implemented

| Model | Description |
|-------|-------------|
| Logistic Regression | Baseline binary classifier |
| Random Forest Classifier | Default parameters |
| Random Forest Classifier (Hyperparameter Tuned) | Optimized parameters for best performance |
| Random Forest Classifier (Threshold Adjusted) | Decision threshold tuned to improve classification performance |

---

## 📊 Model Evaluation
- Metrics used:
  - Accuracy  
  - Precision  
  - Recall  
  - F1-Score  
  - ROC-AUC  
- Confusion matrix used to visualize performance  

---

## 🔧 Hyperparameter Tuning
- Used GridSearchCV to optimize:
  - `n_estimators`  
  - `max_depth`  
  - `min_samples_split`  
- Selected best combination based on cross-validation scores

---

## 🔍 Threshold Tuning
- Adjusted classification threshold from default 0.5 to improve:
  - Recall for churn class  
  - Business-relevant predictions  
- Analyzed trade-offs using ROC and Precision-Recall curves

---

## ❌ Error Analysis
- Examined false positives and false negatives  
- Identified customer segments with higher prediction errors  
- Improved feature selection and threshold tuning accordingly

---

## 🚀 Model Deployment
- **Flask API** created for inference  
- **Streamlit App** built for end-user interaction  
- Complete pipeline: CSV → Model → Prediction → UI  

---

## 🛠️ Tech Stack
- **Python**  
- **Pandas, NumPy**  
- **Seaborn, Matplotlib**  
- **Scikit-learn**  
- **Flask, Streamlit**  
- **Git & Bash**

---

## 🌟 Key Learnings
- Hands-on experience with multiple models and hyperparameter tuning  
- End-to-end ML workflow: EDA → Cleaning → Feature Engineering → Training → Deployment  
- Handling imbalanced datasets and threshold tuning  
- Real-world insights for business decisions  
- Error analysis and model optimization techniques  

---

## 📌 Additional Projects
- **SaaS Churn Prediction (Synthetic Data):**  
  - Applied ML algorithms to synthetic SaaS datasets  
  - Practiced model building, evaluation, and deployment

---

✨ *This project demonstrates a complete real-world ML workflow from raw data to deployment with multiple modeling strategies and optimization techniques.*
# Kaggle_Churn_Pred-E2E-
