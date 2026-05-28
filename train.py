import pandas as pd
import numpy as np
import re
import string
import joblib

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report

# Load datasets
fake = pd.read_csv('data/Fake.csv')
true = pd.read_csv('data/True.csv')

# Add labels
fake['label'] = 0
true['label'] = 1

# Combine datasets
news = pd.concat([fake, true], axis=0)

# Shuffle data
news = news.sample(frac=1).reset_index(drop=True)

# Keep important columns
news = news[['text', 'label']]

# Text cleaning function

def clean_text(text):
    text = text.lower()
    text = re.sub(r'\[.*?\]', '', text)
    text = re.sub(r'https?://\S+|www\.\S+', '', text)
    text = re.sub(r'<.*?>+', '', text)
    text = re.sub(r'[%s]' % re.escape(string.punctuation), '', text)
    text = re.sub(r'\n', '', text)
    text = re.sub(r'\w*\d\w*', '', text)
    return text

# Apply cleaning
news['text'] = news['text'].apply(clean_text)

# Split data
x = news['text']
y = news['label']

x_train, x_test, y_train, y_test = train_test_split(
    x, y, test_size=0.25, random_state=42
)

# TF-IDF Vectorizer
vectorizer = TfidfVectorizer(stop_words='english', max_df=0.7)

xv_train = vectorizer.fit_transform(x_train)
xv_test = vectorizer.transform(x_test)

# Model
model = LogisticRegression()

model.fit(xv_train, y_train)

# Predictions
pred = model.predict(xv_test)

# Accuracy
accuracy = accuracy_score(y_test, pred)

print("Accuracy:", accuracy)

print("\nClassification Report:\n")
print(classification_report(y_test, pred))

# Save model
joblib.dump(model, 'model/fake_news_model.pkl')
joblib.dump(vectorizer, 'model/vectorizer.pkl')

print("\nModel Saved Successfully!")