import pandas as pd
import nltk
from nltk.corpus import stopwords
from collections import Counter
import string
import matplotlib.pyplot as plt


nltk.download('stopwords')
stpo_words = set(stopwords.words('english'))

df = pd.read_csv('Dataset .csv')

review_col = "Cuisines"
rating_col = "Aggregate rating"

def clean_text(text):
    text = str(text).lower()
    text = text.translate(str.maketrans('', '', string.punctuation))
    words = text.split()
    words = [w for w in words if w not in stpo_words]
    return words

df["tokens"] = df[review_col].apply(clean_text)

positive_words = df[df[rating_col] >= 4]["tokens"].sum()
negative_words = df[df[rating_col] <= 2]["tokens"].sum()

print("Top 10 Positive Words:")
print(Counter(positive_words).most_common(10))

print("\nTop 10 Negative Words:")
print(Counter(negative_words).most_common(10))

df["review_length"] = df["tokens"].apply(len)
print("\nAverage Review Length:", df["review_length"].mean())

correlation = df["review_length"].corr(df[rating_col])
print("Correlation between Review Length and Rating:", correlation)

plt.scatter(df[rating_col], df["review_length"])
plt.xlabel("Rating")
plt.ylabel("Cuisine Text Length (words)")
plt.title("Cuisine Text Length vs Rating")
plt.show()