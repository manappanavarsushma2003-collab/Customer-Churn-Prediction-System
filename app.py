import streamlit as st
import pickle
import numpy as np

# Load model
model = pickle.load(open("knn_model.pkl", "rb"))

st.title("Customer Churn Prediction System")

st.write("Enter Customer Details:")

# -------- INPUTS -------- #

age = st.number_input("Age", 18, 100)
income = st.number_input("Income")
spending = st.number_input("Spending Score")

purchase = st.number_input("Purchase Amount")
review = st.number_input("Review Score", 1, 5)
session = st.number_input("Session Time")

returns = st.selectbox("Returns", [0,1])
is_active = st.selectbox("Is Active", [0,1])
discount = st.selectbox("Discount Used", [0,1])

# Categorical → Encode manually

gender = st.selectbox("Gender", ["Male", "Female"])
gender = 1 if gender == "Male" else 0

product = st.selectbox("Product Category", ["Electronics", "Clothing", "Other"])
product = 0 if product=="Electronics" else 1 if product=="Clothing" else 2

payment = st.selectbox("Payment Method", ["Card", "Cash", "UPI"])
payment = 0 if payment=="Card" else 1 if payment=="Cash" else 2

city = st.selectbox("City", ["City1", "City2", "City3"])
city = 0 if city=="City1" else 1 if city=="City2" else 2

state = st.selectbox("State", ["State1", "State2", "State3"])
state = 0 if state=="State1" else 1 if state=="State2" else 2

country = st.selectbox("Country", ["India", "USA", "Other"])
country = 0 if country=="India" else 1 if country=="USA" else 2

browser = st.selectbox("Browser", ["Chrome", "Firefox", "Edge"])
browser = 0 if browser=="Chrome" else 1 if browser=="Firefox" else 2

device = st.selectbox("Device", ["Mobile", "Laptop", "Tablet"])
device = 0 if device=="Mobile" else 1 if device=="Laptop" else 2

# Date features (already created)
year = st.number_input("Year")
month = st.number_input("Month", 1, 12)
day = st.number_input("Day", 1, 31)

recency = st.number_input("Recency (days)")

# -------- PREDICT -------- #

if st.button("Predict"):

    data = np.array([[
        age, income, spending,
        purchase, product, payment,
        city, state, country,
        is_active, returns, discount,
        review, browser, device,
        session, recency, year, month
    ]])

    prediction = model.predict(data)

    if prediction[0] == 1:
        st.error("Customer is likely to churn ❌")
    else:
        st.success("Customer will not churn ✅")