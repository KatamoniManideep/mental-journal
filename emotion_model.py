import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

data = pd.read_csv("emotion_train.csv")

X=data['text']
Y=data['emotion']

vectorizer = TfidfVectorizer()
x_vec= vectorizer.fit_transform(X)

model = LogisticRegression(max_iter=1000)
model.fit(x_vec,Y)

import pickle

with open("emotion_model.pkl", "wb") as f:
    pickle.dump(model, f)

with open("emotion_vectorizer.pkl", "wb") as f:
    pickle.dump(vectorizer, f)


def predict_emotion(text):
    text_vec=vectorizer.transform([text])
    return model.predict(text_vec)[0]