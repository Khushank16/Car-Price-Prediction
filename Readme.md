# 🚗 Car Price Prediction using Machine Learning

## 📌 Project Overview

This project predicts the selling price of a used car using a **Decision Tree Regressor** machine learning model.

The application is built using Streamlit and allows users to enter car details and get an estimated selling price.

## 🎯 Project Features

- Car name selection
- Manufacturing year input
- Present price and kilometers driven
- Fuel type selection
- Seller type selection
- Transmission selection
- Real-time selling price prediction
- User-friendly Streamlit interface

## 🧠 Machine Learning Model

- **Algorithm:** Decision Tree Regressor
- **Model Score:** 93.4%
- **Target Variable:** Selling_Price
- **Encoding:** Label Encoding
- **Standardization:** Not used

## 📊 Dataset Features

The model uses the following input features:

- Car_Name
- Year
- Present_Price
- Kms_Driven
- Fuel_Type
- Seller_Type
- Transmission

Target variable: `Selling_Price`

The `Owner` column was excluded during model training.

## 🛠️ Technologies Used

- Python
- Pandas
- Scikit-learn
- Streamlit
- Pickle
- Git & GitHub

## 📂 Project Structure

```text
Car-Price-Prediction/
│
├── app.py
├── best_model.pkl
├── encoders.pkl
├── requirements.txt
└── README.md
```

## 🚀 Run Locally

1. Clone the repository:

```bash
git clone git@github.com:Khushank16/Car-Price-Prediction.git
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Run the Streamlit application:

```bash
streamlit run app.py
```

## 🌐 Live Demo

[Click here to try ](https://car-price-prediction-qr7f6nqwxvayb5jy7lnvyx.streamlit.app/)

## 👨‍💻 Author

**Khushank Dutt**

Applied AI & Data Science Student

