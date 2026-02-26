# 🌾 Crop Recommendation System Using Machine Learning

## 📌 Project Overview

This project predicts the most suitable crop to grow based on soil nutrients and weather conditions using Machine Learning algorithms.  

The system helps farmers make data-driven decisions by recommending the best crop for given environmental conditions.

---

## 🎯 Problem Statement

Farmers often struggle to choose the right crop due to varying soil quality and climate conditions.  

This project builds a supervised machine learning classification model that recommends the optimal crop based on:

- Nitrogen (N)
- Phosphorus (P)
- Potassium (K)
- Temperature
- Humidity
- pH value
- Rainfall

---

## 🧠 Machine Learning Algorithms Used

The following classification models were implemented and compared:

- Logistic Regression  
- Decision Tree Classifier  
- Random Forest Classifier  

Evaluation metrics used:

- Accuracy  
- Precision  
- Recall  
- F1-Score  
- Confusion Matrix  

Random Forest achieved the highest performance and was selected for deployment.

---

## 🛠 Technologies Used

- Python  
- Pandas  
- NumPy  
- Scikit-learn  
- Matplotlib  
- Seaborn  
- Streamlit  

---

## 📂 Project Structure
Crop-Recommendation-System/
│
├── app.py
├── crop_model.pkl
├── scaler.pkl
├── label_encoder.pkl
├── requirements.txt
└── README.md

---

## 🚀 How to Run the Project

### 1️⃣ Install Required Libraries

```bash
pip install -r requirements.txt

### 2️⃣ Run Streamlit App
streamlit run app.py