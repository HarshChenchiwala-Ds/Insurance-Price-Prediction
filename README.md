
# 🏥 Insurance Premium Prediction – Flask Web App

<p align="center">
  <img src="https://img.shields.io/badge/Flask-App-blue"> 
  <img src="https://img.shields.io/badge/Machine%20Learning-Regression-green">
  <img src="https://img.shields.io/badge/Python-3.10+-yellow">
</p>

---

## 📌 Overview
This is a **Flask-based Machine Learning Web Application** that predicts **Medical Insurance Premiums** based on personal attributes like:

- Age  
- Gender  
- BMI category  
- Smoking status  
- Region  

The app uses trained ML models to generate instant predictions through a clean and simple web interface.

---

## ⭐ Model Performance (Evaluation Scores)

| Model Name             | R² Score |
|------------------------|----------|
| **Linear Regression**  | **0.94** |
| **Random Forest**      | **0.98** |

Random Forest performs best and is used as the **final prediction model**.

---

## 📁 Project Structure
```
📁 Insurance-Premium-Prediction
│
├── app.py
├── model.pkl
├── Insurance Price Prediction.ipynb
├── templates/
│   └── index.html
├── static/
├── requirements.txt
└── README.md
```

---

## 🧠 Model Details
- Dataset includes medical cost attributes such as **age**, **BMI**, **sex**, **smoking**, **region**, etc.  
- Categorical variables are encoded using **OneHotEncoder**.  
- Scaling applied on numerical columns.  
- Random Forest selected due to highest accuracy score.

---

## ▶️ How to Run the Project

### 1️⃣ Install Dependencies
```
pip install -r requirements.txt
```

### 2️⃣ Start the Flask Application
```
python app.py
```

### 3️⃣ Open in Browser  
Go to: **http://127.0.0.1:5000/**


---

## 🔧 Tech Stack
- **Python**
- **Flask**
- **Scikit-learn**
- **HTML**

---

## 📦 Requirements
Your `requirements.txt` should include:

```
Flask
numpy
pandas
scikit-learn
```

---

## 🧾 License
MIT License

---

## 👨‍💻 Author  
**Harsh Chenchiwala**  

🔗 LinkedIn: https://www.linkedin.com/in/harsh-chenchiwala-coder
