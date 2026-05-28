import joblib
import re
import string

# Load model and vectorizer
model = joblib.load('model/fake_news_model.pkl')
vectorizer = joblib.load('model/vectorizer.pkl')

# Clean text

def clean_text(text):
    text = text.lower()
    text = re.sub(r'\[.*?\]', '', text)
    text = re.sub(r'https?://\S+|www\.\S+', '', text)
    text = re.sub(r'<.*?>+', '', text)
    text = re.sub(r'[%s]' % re.escape(string.punctuation), '', text)
    text = re.sub(r'\n', '', text)
    text = re.sub(r'\w*\d\w*', '', text)
    return text

# User input
news = input('Enter News Text: ')
# Process
cleaned = clean_text(news)
vectorized = vectorizer.transform([cleaned])

# Predict
prediction = model.predict(vectorized)

if prediction[0] == 1:
    print('\nThis News is REAL')
else:
    print('\nThis News is FAKE')
    