import streamlit as st

st.title("Student Information")

st.header("Personal Details")
name = st.text_input("Enter your name")
age = st.number_input("Enter your age", 5, 15)

st.header("Favourite Subject")
subject = st.radio("Choose your subject",
                   ["English", "Maths", "Science"])

like_coding = st.checkbox("Do you like coding?")

if st.button("Submit"):
    st.success("Information submitted successfully!")

st.write("Name:", name)
st.write("Age:", age)
st.write("Subject:", subject)
st.write("Likes coding:", like_coding)
