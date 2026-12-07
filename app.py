import streamlit as st

st.set_page_config(page_title="Sahulat Support Automation", page_icon="🤖")

st.title("🤖 Sahulat Support Automation")
st.write("Welcome! Enter your customer support query below:")

user_name = st.text_input("Your Name")
user_issue = st.text_area("Describe your issue or message")

if st.button("Submit Query"):
    if user_name and user_issue:
        st.success(f"Thank you, {user_name}! Your request has been received and forwarded to our AI Support Agent.")
    else:
        st.warning("Please enter both your name and your message.")
