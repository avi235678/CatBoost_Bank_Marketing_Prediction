import streamlit as st
import pandas as pd
import pickle

# --------------------------------
# 1. Page Configuration
# --------------------------------

st.set_page_config(
    page_title="Bank Marketing Prediction",
    page_icon="🏦",
    layout="wide"
)

# --------------------------------
# 2. Load Trained Model
# --------------------------------

@st.cache_resource
def load_model():
    with open("models/Final_CatBoost_Model.pkl", "rb") as file:
        model = pickle.load(file)
    return model

model = load_model()

# --------------------------------
# 3. Application Heading
# --------------------------------

st.title("🏦 Bank Marketing Prediction")

st.subheader("Term Deposit Subscription Prediction")

st.write(
    "Predict whether a customer will subscribe "
    "to a bank term deposit using CatBoost Machine Learning Model."
)

st.success("CatBoost Model Loaded Successfully!")

st.divider()

# --------------------------------
# 4. Customer Information
# --------------------------------

st.header("Enter Customer Details")

col1, col2 = st.columns(2)

with col1:

    age = st.number_input(
        "Age",
        min_value=18,
        max_value=100,
        value=30
    )

    job = st.selectbox(
        "Job",
        [
            "admin.", "blue-collar", "entrepreneur",
            "housemaid", "management", "retired",
            "self-employed", "services", "student",
            "technician", "unemployed", "unknown"
        ]
    )

    marital = st.selectbox(
        "Marital Status",
        ["married", "single", "divorced"]
    )

    education = st.selectbox(
        "Education",
        ["primary", "secondary", "tertiary", "unknown"]
    )

    default = st.selectbox(
        "Credit in Default",
        ["no", "yes"]
    )

    balance = st.number_input(
        "Account Balance",
        value=1000
    )

    housing = st.selectbox(
        "Housing Loan",
        ["yes", "no"]
    )

    loan = st.selectbox(
        "Personal Loan",
        ["yes", "no"]
    )

with col2:

    contact = st.selectbox(
        "Contact Type",
        ["cellular", "telephone", "unknown"]
    )

    day = st.number_input(
        "Last Contact Day",
        min_value=1,
        max_value=31,
        value=15
    )

    month = st.selectbox(
        "Last Contact Month",
        [
            "jan", "feb", "mar", "apr", "may", "jun",
            "jul", "aug", "sep", "oct", "nov", "dec"
        ]
    )

    duration = st.number_input(
        "Call Duration (seconds)",
        min_value=0,
        value=180
    )

    campaign = st.number_input(
        "Number of Contacts During Campaign",
        min_value=1,
        value=1
    )

    pdays = st.number_input(
        "Days Since Previous Contact",
        min_value=-1,
        value=-1
    )

    previous = st.number_input(
        "Number of Previous Contacts",
        min_value=0,
        value=0
    )

    poutcome = st.selectbox(
        "Previous Campaign Outcome",
        ["unknown", "failure", "other", "success"]
    )

st.divider()

# --------------------------------
# 5. Prediction Button
# --------------------------------

if st.button("Predict Customer Subscription", type="primary"):

    # Create Input DataFrame

    input_data = pd.DataFrame({

        "age": [age],
        "job": [job],
        "marital": [marital],
        "education": [education],
        "default": [default],
        "balance": [balance],
        "housing": [housing],
        "loan": [loan],
        "contact": [contact],
        "day": [day],
        "month": [month],
        "duration": [duration],
        "campaign": [campaign],
        "pdays": [pdays],
        "previous": [previous],
        "poutcome": [poutcome]

    })

    # Predict Result

    prediction = model.predict(input_data)

    result = str(prediction[0]).lower()

    st.divider()

    st.header("Prediction Result")

    if result in ["yes", "1", "true"]:

        st.success(
            "Customer is likely to Subscribe to Term Deposit! 🎉"
        )

    else:

        st.warning(
            "Customer is unlikely to Subscribe to Term Deposit."
        )

    # Prediction Probability

    probabilities = model.predict_proba(input_data)[0]

    classes = [str(c).lower() for c in model.classes_]

    if "yes" in classes:

        yes_index = classes.index("yes")

        yes_probability = probabilities[yes_index] * 100

        st.metric(
            "Subscription Probability",
            f"{yes_probability:.2f}%"
        )

        st.progress(float(probabilities[yes_index]))

    st.write("Prediction completed successfully!")

# --------------------------------
# 6. Important Information
# --------------------------------

st.divider()

st.caption(
    "Note: Call duration is known only after a customer call. "
    "This model's prediction includes call duration."
)

st.caption("Developed using Python, Streamlit and CatBoost.")