import streamlit as st
import send_email
import pandas as pd
df=pd.read_csv("004 topics.csv")
st.header("Contact Us")
with st.form(key="email_forms"):
    user_email=st.text_input("Your Email Address")
    option=st.selectbox("What topic do you want to discuss",df["topic"])
    text=st.text_area("Text")
    text=f"""\
    Subject: New email from {user_email}
    Topic: {option}
    {text}"""
    button=st.form_submit_button("Submit")
    if button:
        send_email.send_email(receiver=user_email,text=text)
        st.info("Email sent successfully")



