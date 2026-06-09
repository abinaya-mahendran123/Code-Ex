import streamlit as st
import google.generativeai as genai 
genai.configure(api_key="YOUR API KEY ")
model = genai.GenerativeModel("gemini-2.5-flash")
st.title("Code AI Exxplainer")
prompt=st.text_input("Enter your title:")
a="You are a Code AI explainer. You will be given a code snippet and you will explain the code in simple terms.The key features of the explanation should be code snippet and explanation and add comments"
if st.button("submit"):
    response=model.generate_content(a+prompt)
    st.write(response.text)