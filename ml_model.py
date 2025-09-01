import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.ensemble import RandomForestClassifier
import pickle
import re

# Train once and save model
def train_model():
    data = pd.read_csv("dataset.csv")
    X = pd.DataFrame()
    X['length'] = data['url'].apply(len)
    X['has_hyphen'] = data['url'].apply(lambda x: 1 if '-' in x else 0)
    X['has_ip'] = data['url'].apply(lambda x: 1 if re.match(r'^http[s]?://(\d{1,3}\.){3}\d{1,3}', x) else 0)
    y = data['phishing']

    model = RandomForestClassifier(n_estimators=50, random_state=42)
    model.fit(X, y)

    with open("ml_model.pkl", "wb") as f:
        pickle.dump(model, f)

def predict_url(url):
    with open("ml_model.pkl", "rb") as f:
        model = pickle.load(f)

    features = pd.DataFrame([{
        'length': len(url),
        'has_hyphen': 1 if '-' in url else 0,
        'has_ip': 1 if re.match(r'^http[s]?://(\d{1,3}\.){3}\d{1,3}', url) else 0
    }])
    pred = model.predict_proba(features)[0][1]  # Probability of phishing
    return round(pred * 100, 2)
