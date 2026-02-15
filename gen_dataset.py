import pandas as pd

positive = [
    "I feel happy today",
    "Life is going well",
    "I am grateful",
    "This is a great day",
    "I feel calm and relaxed",
    "Things are improving",
    "I enjoyed my day",
    "I feel hopeful",
    "I am proud of myself",
    "Today was productive"
]

negative = [
    "I feel sad",
    "I am very stressed",
    "Today was terrible",
    "I feel lonely",
    "I am exhausted",
    "I feel anxious",
    "Nothing is going right",
    "I feel overwhelmed",
    "I am frustrated",
    "Today was difficult"
]

rows = []

for _ in range(5):  # repeat to make 100 rows
    for p in positive:
        rows.append([p, "positive"])
    for n in negative:
        rows.append([n, "negative"])

df = pd.DataFrame(rows, columns=["text", "label"])
df.to_csv("dataset.csv", index=False)

print("dataset.csv created with", len(df), "rows")
