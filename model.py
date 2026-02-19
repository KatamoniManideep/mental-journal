import pandas as pd
import nltk
import pickle

from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

nltk.download('stopwords')
nltk.download('wordnet')
nltk.download('omw-1.4')

data =pd.read_csv("dataset.csv")

stop_words = set(stopwords.words("english"))
lemmatizer = WordNetLemmatizer()

def preprocess(text):
    words = text.lower().split()

    words=[
        lemmatizer.lemmatize(w)
        for w in words
        if w not in stop_words
    ]

    return " ".join(words)

data["text"] = data["text"].apply(preprocess)

x= data["text"]
y= data["label"]

vectorizer = TfidfVectorizer()
x_vec = vectorizer.fit_transform(x)

x_train, x_test,y_train,y_test = train_test_split(
    x_vec,y, test_size=0.2, random_state=42
)

model = LogisticRegression()
model.fit(x_train,y_train)

preds = model.predict(x_test)
print("Accuracy: ",accuracy_score(y_test,preds))

with open("sentiment_model.pkl","wb") as f:
    pickle.dump(model,f)

with open("sentiment_vectorizer.pkl","wb") as f:
    pickle.dump(vectorizer,f)

def predict_sentiment(text):
    text = preprocess(text)
    text_vec = vectorizer.transform([text])
    return model.predict(text_vec)[0]