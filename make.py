import pandas as pd

df = pd.read_csv("train.txt", sep=None, engine="python")
df.to_csv("emotion_train.csv", index=False)

df = pd.read_csv("test.txt", sep=None, engine="python")
df.to_csv("emotion_test.csv", index=False)

