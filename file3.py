import streamlit as st
loan=st.number_input("Enter loan Amount")
tenure=st.number_input("ENter the tenure in years")
rate_of_interest=st.number_input("Enter the rate of interest annually")

if st.button("Calculate Emi"):
    monthly_rate_of_interest=rate_of_interest/(12*100)
    tenure_in_months=tenure*12
    emi=loan*monthly_rate_of_interest*((1+monthly_rate_of_interest)**tenure_in_months)/(((1+monthly_rate_of_interest)**tenure_in_months)-1)
    total_emi=emi*tenure_in_months
    total_interest=total_emi-loan
    st.write(f"Emi amount per month {emi:.2f}")
    st.write(f"otal interest paid {total_interest:.2f}")