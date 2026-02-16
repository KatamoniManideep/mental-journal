import streamlit as st
from model import predict_sentiment

st.title('Mental Health Journal')

text = st.text_area('Write how you feel today:')

if st.button("Analyze"):
    if text.strip() == "":
        st.write("Please enter something.")
    else:
        sentiment= predict_sentiment(text)
        st.write("Sentiment:", sentiment)

        if sentiment == "negative":
            st.write("I'm here for you. Want to talk more?")
        else:
            st.write("Glad you're feeling positive today.")
