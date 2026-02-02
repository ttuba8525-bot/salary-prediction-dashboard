💼 AI Salary Prediction Dashboard
Data Scientist Salary Prediction using Polynomial Regression
📌 Project Overview

The AI Salary Prediction Dashboard is a full-stack machine learning application designed to predict the annual salary of a Data Scientist based on multiple professional and organizational factors.
The system leverages Polynomial Regression to model non-linear salary trends and provides predictions through a Flask-based REST API, which is integrated with an interactive web dashboard.

This project demonstrates the complete ML lifecycle, including data preprocessing, model training, backend API development, frontend integration, and real-time prediction.

🚀 Key Features

🔮 Salary Prediction using Polynomial Regression

🧠 Explainable AI Insights based on user inputs

📊 Interactive Dashboard UI with charts and KPI cards

🔁 Frontend–Backend Integration via REST API

🌐 Country, Experience & Company-based Analysis

📈 Monthly & Yearly Salary Breakdown

⚙️ Scalable and Modular Architecture

🧠 Machine Learning Model

Algorithm Used: Polynomial Regression

Why Polynomial Regression?

Captures non-linear salary growth

Simple, interpretable, and efficient

Ideal for experience-based salary prediction

Target Variable:

salary_in_usd (annual salary)

📂 Dataset Information

Dataset Name: ds_salaries.csv

Source: Kaggle – Data Science Salaries Dataset

Records: Global data science salary entries

Features Used:

years_experience

country

employment_type

remote_ratio

company_size

The dataset contains salary information across different countries, experience levels, employment types, and company sizes, making it suitable for real-world salary modeling.

🏗️ System Architecture
Frontend (HTML, CSS, JS)
        ↓  (HTTP POST)
Flask REST API (/predict)
        ↓
Polynomial Regression Model
        ↓
Predicted Salary (JSON)
        ↓
Dashboard UI + AI Insights

🧩 Tech Stack
🔹 Frontend

HTML5

CSS3

JavaScript

Chart.js

🔹 Backend

Python

Flask

Flask-CORS

🔹 Machine Learning

Scikit-learn

Pandas

NumPy

Joblib

📁 Project Structure
salary-prediction-project/
│
├── backend/
│   ├── app.py
│   ├── train_model.py
│   ├── models/
│   │   └── salary_model.pkl
│   └── requirements.txt
│
├── frontend/
│   └── index.html
│
├── dataset/
│   └── ds_salaries.csv
│
├── .gitignore
└── README.md

▶️ How to Run the Project
1️⃣ Clone the Repository
git clone https://github.com/your-username/salary-prediction-project.git
cd salary-prediction-project

2️⃣ Install Backend Dependencies
cd backend
pip install -r requirements.txt

3️⃣ Run the Backend Server
python app.py


Backend will run at:

http://127.0.0.1:5000

4️⃣ Run the Frontend Server

Open a new terminal:

cd frontend
python -m http.server 8000

5️⃣ Open the Dashboard

Open your browser and go to:

http://127.0.0.1:8000/index.html

🔌 API Details
POST /predict

Request (JSON):

{
  "years_experience": 2,
  "country": "India",
  "employment_type": "Full-time",
  "remote_ratio": 0,
  "company_size": "S"
}


Response (JSON):

{
  "predicted_salary": 686050.23
}

📊 Output & Results

Predicts annual salary

Displays:

Yearly salary

Monthly salary

Confidence range

AI-based insights

Real-time UI updates

✅ Strengths of the System

End-to-end ML deployment

Clean full-stack separation

Real-world dataset

Explainable predictions

Easy to extend and deploy

⚠️ Limitations

Job title and education level not included

Uses a single ML algorithm

Performance depends on dataset quality

🔮 Future Enhancements

Add job title & skill-based prediction

Use advanced models (XGBoost, Random Forest)

Deploy on cloud platforms (AWS, Render, Heroku)

Add authentication and user profiles

Improve model accuracy with more features

🎓 Academic Relevance

This project is ideal for:

BE / BTech (AI & ML, CSE, IT)

Mini & Major Projects

Project Expo / Viva Demonstrations

Full-stack ML learning

📚 References

Kaggle – Data Science Salaries Dataset

Scikit-learn Documentation

Flask Documentation

Pandas & NumPy Documentation

Chart.js Documentation

👩‍💻 Author

Tuba Tasneem
AI & ML Engineering Student