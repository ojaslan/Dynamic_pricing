# 💰 AI Smart Dynamic Pricing System

## 🚀 Overview

This project is an **AI-powered Dynamic Pricing Engine** that predicts the optimal price of a product/service in real-time based on demand, supply, competition, and external factors.

It simulates real-world pricing strategies used by companies like Uber, Amazon, and airlines.

---

## 🎯 Objective

To build a machine learning system that:

* Adjusts prices dynamically
* Maximizes revenue
* Stays competitive in the market
* Reacts to real-time conditions

---

## 🧠 Features

* 📊 Demand-based pricing
* 📦 Inventory-aware adjustments
* 🏁 Competitor price comparison
* 🌦 Weather impact simulation
* ⏰ Time-based pricing (peak vs off-peak)
* 🚦 Traffic-based surge logic
* 🤖 Machine Learning model (XGBoost)
* 🎨 Interactive UI using Streamlit

---

## 🏗️ Project Structure

```
dynamic_pricing_engine/
│
├── data/
│   └── pricing_data.csv
│
├── model/
│   ├── train.py
│   ├── model.pkl
│   └── encoders.pkl
│
├── app/
│   └── app.py
│
├── utils/
│   ├── features.py
│   └── __init__.py
│
├── requirements.txt
└── README.md
```

---

## ⚙️ Tech Stack

* Python
* Pandas & NumPy
* Scikit-learn
* XGBoost
* Streamlit
* Joblib

---

## 📊 Dataset

Synthetic dataset with 50,000 rows including:

* demand
* inventory
* base_price
* competitor_price
* time_of_day
* day_of_week
* weather
* is_holiday
* customer_rating
* traffic_level
* final_price (target)

---

## 🔧 Feature Engineering

* demand_supply_ratio
* price_gap
* high_demand_flag
* is_raining
* market_noise

---

## 🧪 Model

* Algorithm: XGBoost Regressor
* Predicts: `final_price`
* Handles nonlinear relationships and real-world complexity

---

## ▶️ How to Run

### 1. Create Virtual Environment

```
python -m venv venv
```

Activate:

```
venv\Scripts\activate   (Windows)
source venv/bin/activate (Mac/Linux)
```

---

### 2. Install Dependencies

```
pip install -r requirements.txt
```

---

### 3. Train Model

```
python model/train.py
```

---

### 4. Run Streamlit App

```
cd app
streamlit run app.py
```

---

## 💡 How It Works

1. User inputs real-time conditions via UI
2. Features are engineered
3. Model predicts optimal price
4. System suggests price adjustments

---

## 📈 Real-World Applications

* 🚕 Ride-hailing apps (surge pricing)
* 🛒 E-commerce platforms
* ✈️ Airline ticket pricing
* 🍔 Food delivery services
* 🏨 Hotel booking systems

---

## 🧠 Key Learning Outcomes

* End-to-end ML pipeline
* Feature engineering
* Model training & deployment
* Real-world business problem solving
* Building interactive dashboards

---

## 🚀 Future Improvements

* Integrate live Weather API
* Auto-refresh pricing system
* Add data visualization charts
* Deploy on cloud (Streamlit Cloud / AWS)

---

## 👨‍💻 Author

* Built as an industry-level internship project
* Focused on real-world applicability and business logic

---

## ⭐ Conclusion

This project demonstrates how machine learning can be used to make **intelligent pricing decisions in real-time**, helping businesses maximize profit while staying competitive.

---
