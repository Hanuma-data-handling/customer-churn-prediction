
import streamlit as st
import pandas as pd
import joblib

# Load trained model
model = joblib.load("customer-churn-project/customer_churn_model.pkl")

st.set_page_config(page_title="Customer Churn Prediction")

st.title("Customer Churn Prediction System")

st.write("Enter customer details to predict churn.")

# Customer inputs
tenure = st.number_input("Tenure (Months)", min_value=0, max_value=100, value=12)

monthly_charges = st.number_input("Monthly Charges", min_value=0.0, value=70.0)

total_charges = st.number_input("Total Charges", min_value=0.0, value=840.0)

senior_citizen = st.selectbox("Senior Citizen", [0, 1])

partner = st.selectbox("Has Partner?", ["Yes", "No"])

dependents = st.selectbox("Has Dependents?", ["Yes", "No"])

internet_service = st.selectbox("Internet Service", ["DSL", "Fiber optic", "No"])

online_security = st.selectbox("Online Security", ["Yes", "No", "No internet service"])

tech_support = st.selectbox("Tech Support", ["Yes", "No", "No internet service"])

contract = st.selectbox("Contract", ["Month-to-month", "One year", "Two year"])

paperless_billing = st.selectbox("Paperless Billing", ["Yes", "No"])

payment_method = st.selectbox(
    "Payment Method",
    ["Electronic check", "Mailed check",
     "Bank transfer (automatic)", "Credit card (automatic)"]
)

if st.button("Predict Churn"):

    customer = pd.DataFrame([{
        "SeniorCitizen": senior_citizen,
        "Partner": partner,
        "Dependents": dependents,
        "tenure": tenure,
        "InternetService": internet_service,
        "OnlineSecurity": online_security,
        "TechSupport": tech_support,
        "Contract": contract,
        "PaperlessBilling": paperless_billing,
        "PaymentMethod": payment_method,
        "MonthlyCharges": monthly_charges,
        "TotalCharges": total_charges
    }])

    customer_encoded = pd.get_dummies(customer, drop_first=True)

    customer_encoded = customer_encoded.reindex(
        columns=model.feature_names_in_,
        fill_value=0
    )

    prediction = model.predict(customer_encoded)[0]

    probability = model.predict_proba(customer_encoded)[0][1]

    if prediction == 1:
        st.error("Customer is likely to leave!")
    else:
        st.success("Customer is likely to stay!")

    st.write("Churn Probability:", round(probability * 100, 2), "%")


# CUSTOMER ANALYTICS
st.divider()
st.header("Customer Analytics")

# Load cleaned dataset
data = pd.read_csv("customer-churn-project/cleaned_telco_data.csv")

total_customers = len(data)
churned = (data["Churn"] == "Yes").sum()
stayed = (data["Churn"] == "No").sum()

churn_rate = (churned / total_customers) * 100

# Display metrics
col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Customers", total_customers)
col2.metric("Churned Customers", churned)
col3.metric("Stayed Customers", stayed)
col4.metric("Churn Rate", f"{churn_rate:.2f}%")

# Churn distribution chart
st.subheader("Customer Churn Distribution")

churn_counts = data["Churn"].value_counts()

st.bar_chart(churn_counts)



# CUSTOMER ANALYTICS
st.divider()
st.header("Customer Analytics")

# Load cleaned dataset
data = pd.read_csv("customer-churn-project/cleaned_telco_data.csv")

total_customers = len(data)
churned = (data["Churn"] == "Yes").sum()
stayed = (data["Churn"] == "No").sum()

churn_rate = (churned / total_customers) * 100

# Display metrics
col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Customers", total_customers)
col2.metric("Churned Customers", churned)
col3.metric("Stayed Customers", stayed)
col4.metric("Churn Rate", f"{churn_rate:.2f}%")

# Churn distribution chart
st.subheader("Customer Churn Distribution")

churn_counts = data["Churn"].value_counts()

st.bar_chart(churn_counts)



# CUSTOMER ANALYTICS
st.divider()
st.header("Customer Analytics")

# Load cleaned dataset
data = pd.read_csv("customer-churn-project/cleaned_telco_data.csv")

total_customers = len(data)
churned = (data["Churn"] == "Yes").sum()
stayed = (data["Churn"] == "No").sum()

churn_rate = (churned / total_customers) * 100

# Display metrics
col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Customers", total_customers)
col2.metric("Churned Customers", churned)
col3.metric("Stayed Customers", stayed)
col4.metric("Churn Rate", f"{churn_rate:.2f}%")

# Churn distribution chart
st.subheader("Customer Churn Distribution")

churn_counts = data["Churn"].value_counts()

st.bar_chart(churn_counts)



# CHURN ANALYSIS BY CONTRACT
st.divider()
st.header("Churn Analysis by Contract")

contract_churn = pd.crosstab(
    data["Contract"],
    data["Churn"],
    normalize="index"
) * 100

st.subheader("Churn Percentage by Contract")

st.bar_chart(contract_churn)

st.write("Percentage of customers who leave under each contract type:")
st.dataframe(contract_churn.round(2))



# CHURN ANALYSIS BY CONTRACT
st.divider()
st.header("Churn Analysis by Contract")

contract_churn = pd.crosstab(
    data["Contract"],
    data["Churn"],
    normalize="index"
) * 100

st.subheader("Churn Percentage by Contract")

st.bar_chart(contract_churn)

st.write("Percentage of customers who leave under each contract type:")
st.dataframe(contract_churn.round(2))

