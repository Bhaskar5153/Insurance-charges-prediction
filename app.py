import streamlit as st
import requests

st.title("Insurance Charges Prediction")

# user inputs
age = st.number_input("Age", min_value=0, max_value=100, value=25)
sex = st.selectbox("Sex", ["Male", "Female"])
bmi = st.number_input("BMI", min_value=0.0, max_value=60.0, value=20.0)
children = st.number_input("Number of children", min_value=0, max_value=10, value=0)
smoker = st.selectbox("Smoker", ["Yes", "No"])
region = st.selectbox("Region", ["Northeast", "Northwest", "Southeast", "Southwest"])
# url = ""
# payload = {}


if st.button("Predict charges"):
    # call fastapi endpoint
    try:
    
        url = "http://127.0.0.1:8080/predict"

        payload = {
            "age": age,
            "sex": sex,
            "bmi": bmi,
            "children": children,
            "smoker": smoker,
            "region": region
        }

        response = requests.post(url=url, json=payload)
        if response.status_code == 200:
            result = response.json()
            st.success(f"Predicted Insurance Charges: ${result['prediction charges']}")

        else:
            st.error("Error occurred during prediction. Please try again.")

    except requests.exceptions.ConnectionError:
        st.error("Could not connect to the FastAPI server. Please ensure it is running.")

    except Exception as e:
        st.error(f"An unexpected error occurred: {e}")

#     response = requests.post(url, json=payload)

# if response.status_code == 200:
#     result = response.json()
#     st.success(f"Predicted Insurance Charges: ${result['predicted_charges']}")
# else:
#     st.error("Error in prediction. Please try again.")


# try:
    
#     response = requests.post(url=url, json=payload)
#     if response.status_code == 200:
#         result = response.json()
#         st.success(f"Predicted Insurance Charges: ${result['prediction charges']}")

#     else:
#         st.error("Error occurred during prediction. Please try again.")

# except requests.exceptions.ConnectionError:
#     st.error("Could not connect to the FastAPI server. Please ensure it is running.")

# except Exception as e:
#     st.error(f"An unexpected error occurred: {e}")





