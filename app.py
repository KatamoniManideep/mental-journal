import streamlit as st
import pickle

sentiment_model = pickle.load(open("sentiment_model.pkl", "rb"))
sentiment_vectorizer = pickle.load(open("sentiment_vectorizer.pkl", "rb"))

emotion_model = pickle.load(open("emotion_model.pkl", "rb"))
emotion_vectorizer = pickle.load(open("emotion_vectorizer.pkl", "rb"))


st.title("Mental Health Chatbot")


if "messages" not in st.session_state:
    st.session_state["messages"] = []


for msg in st.session_state["messages"]:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])


user_input = st.chat_input("Write how you feel...")

if user_input:
    st.session_state["messages"].append({"role": "user", "content": user_input})

    with st.chat_message("user"):
        st.write(user_input)

    sentiment = predict_sentiment(user_input)
    emotion= predict_emotion(user_input)
    if sentiment == "negative":
        if emotion in ["sadness", "fear"]:
            response = "I'm here with you. Want to talk about what's bothering you?"
        elif emotion == "anger":
            response = "It sounds frustrating. What happened?"
        else:
            response = "I'm listening."
    else:
        if emotion == "joy":
            response = "That's wonderful to hear!"
        else:
            response = "I'm glad you shared that."
    
    with st.chat_message('assistant'):
        st.write(response)
