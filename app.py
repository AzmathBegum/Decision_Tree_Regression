import streamlit as st
import joblib

model = joblib.load("Decision_Tree_Regressor.pkl")
st.title("Decision Tree Regression Model")
st.write("Enter the features to predict the target variable")
feature1 = st.number_input("Hours_Studied")
feature2 = st.number_input("Attendance",min_value = 0, max_value = 100,step = 1)
feature3 = st.number_input("Sleep_Hours",min_value = 0, max_value = 24,step = 1)
feature4 = st.number_input("Previous_Score",min_value = 0, max_value = 100,step = 1)
option = st.selectbox(
    "Internet access",
    ("Yes", "No")
)
if option == "Yes":
    feature5 = 1
else:    
    feature5 = 0
feature6 = st.number_input("Tutor_Session",min_value = 0, max_value = 10,step = 1)
feature7 = st.number_input("Physical_Activity",min_value = 0, max_value = 10,step = 1)
if st.button("Predict"):
    input_data = [[feature1, feature2, feature3, feature4, feature5, feature6, feature7]]
    prediction = model.predict(input_data)
    st.write("Predicted Target Variable:", prediction[0])