🚀 Overview

This project is an AI-powered Dynamic Pricing System that predicts optimal product prices based on real-time business factors such as demand, inventory, competitor pricing, season, and customer segment.

It simulates real-world pricing systems used by companies like Amazon, Flipkart, Uber, and e-commerce marketplaces, where prices change dynamically based on market conditions.

🧠 Features
📦 Synthetic e-commerce dataset generation (500K+ records)
🤖 Machine Learning model (Random Forest Regressor)
📊 Feature engineering pipeline
⚡ FastAPI backend for real-time predictions
🌐 Streamlit frontend dashboard (user interface)
💾 Model persistence using Pickle
🔁 Modular and production-style project structure
🏗️ Project Architecture
dynamic_pricing/
│
├── data/                # Dataset + generator
├── src/                 # ML pipeline (preprocess, features, train, predict)
├── models/             # Saved ML model
├── api/                # FastAPI backend
├── dashboard/          # Streamlit frontend
├── requirements.txt
⚙️ Tech Stack
Python 🐍
Pandas, NumPy
Scikit-learn 🤖
FastAPI ⚡
Streamlit 🌐
Uvicorn
📂 Dataset Information

The dataset simulates real e-commerce transactions with:

Product category
Current price
Demand level
Inventory levels
Competitor price
Seasonality
Customer segment
Optimal price (target variable)
🚀 Setup & Installation
1️⃣ Clone the repository
git clone https://github.com/YOUR_USERNAME/dynamic-pricing-engine.git
cd dynamic-pricing-engine
2️⃣ Create virtual environment
python -m venv venv2

Activate it:

Windows (PowerShell):

venv2\Scripts\activate
3️⃣ Install dependencies
pip install -r requirements.txt
🧪 Run the Project
4️⃣ Generate Dataset (if needed)
python data/generate_data.py
5️⃣ Train ML Model
python -m src.train

✔ This will save model inside:

models/price_model.pkl
⚡ 6️⃣ Run FastAPI Backend
uvicorn api.app:app --reload

Open API docs:

http://127.0.0.1:8000/docs
🌐 7️⃣ Run Streamlit Frontend

Open a new terminal:

streamlit run dashboard/app.py

Open UI:

http://localhost:8501
📌 API Endpoint
POST /predict

Example request:

{
  "product_id": 101,
  "category": "Electronics",
  "current_price": 2500,
  "demand": 70,
  "inventory": 120,
  "competitor_price": 2800,
  "season": "Winter",
  "hour": 14,
  "customer_segment": "Premium"
}
Response:
{
  "optimal_price": 2634.52
}
🧠 Machine Learning Pipeline
Load dataset
Clean and preprocess data
Encode categorical variables
Feature engineering:
price difference
inventory pressure
Train Random Forest Regressor
Save trained model
📊 UI Features (Streamlit)
Input product details
Select category & customer segment
Adjust demand & inventory
Get real-time optimal price prediction