import streamlit as st
import joblib
import pandas as pd

model=joblib.load("rf_model.pkl")
expected_columns=joblib.load("columns.pkl")

# creating ui

st.title("Diabetes Diagnosis Prediction")
st.markdown("Diabetes Prediction based on patient's medical data by M")
st.markdown("Please fill given details")

# getting input as original df

age = st.slider("Age", 10, 90)
bmi = st.number_input("BMI (in kg/m²)", 20, 70, 30)
pregnancies = st.slider("Pregnancies", 0, 5, 2)
glucose = st.number_input("Glucose Level (in mg/dL)", 50, 250, 90)
skin = st.slider("Skin Thickness (in mm)", 7, 99, 30)
bp = st.number_input("Blood Pressure (in mmHg)", 25, 125, 70)
insulin = st.slider("Insulin (in µU/mL)", 14, 750, 95)
dpf = st.number_input("Diabetes Pedigree Function", 0.070, 2.50, 0.50)

#
if st.button("Predict"):
    raw_input = {
        'Pregnancies' : pregnancies,
        'Glucose' : glucose,
        'BloodPressure' : bp,
        'SkinThickness' : skin,
        'Insulin' : insulin,
        'BMI' : bmi,
        'DiabetesPedigreeFunction' : dpf,
        'Age' : age
    }

    input_df = pd.DataFrame([raw_input])

    prediction = model.predict(input_df)
    prob = model.predict_proba(input_df)[0][1]

    st.write("Diabetes Diagnosis Probability:", round(prob*100, 2), "%")

    # showing result
    if prob >=0.4:
        st.error("⚠️High Risk of Diabetes")
    else:
        st.success("✅Low Risk of Diabetes")



