# train_model.py
import os
import pandas as pd
import re
import tldextract
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import joblib

SAMPLE_CSV = """url,label
https://www.google.com,safe
https://www.github.com,safe
https://www.wikipedia.org,safe
https://www.microsoft.com,safe
https://www.apple.com,safe
https://www.amazon.com,safe
https://www.stackoverflow.com,safe
https://www.python.org,safe
https://www.facebook.com,safe
https://www.linkedin.com,safe
http://192.168.0.1,phishing
http://free-money-offer.com,phishing
http://login-paypal-security.com,phishing
http://update-facebook-login.com,phishing
http://bank-verification.xyz,phishing
http://cheap-offer.ru,phishing
http://win-a-prize.online,phishing
http://freebitcoin-fast.net,phishing
http://secure-apple-support.co,phishing
http://update-your-account.info,phishing
"""

# 1) ensure dataset.csv exists
if not os.path.exists("dataset.csv"):
    with open("dataset.csv", "w", encoding="utf-8") as f:
        f.write(SAMPLE_CSV)
    print("Created sample dataset.csv (you can expand it later).")

data = pd.read_csv("dataset.csv")

def extract_features_from_url(url: str):
    # normalize a bit
    if not str(url).startswith(("http://", "https://")):
        url = "http://" + str(url)
    ext = tldextract.extract(url)
    domain = ext.domain or ""
    return {
        "url_length": len(url),
        "num_hyphen": url.count('-'),
        "num_at": url.count('@'),
        "num_question": url.count('?'),
        "num_equal": url.count('='),
        "num_dots": url.count('.'),
        "num_digits": len(re.findall(r'\d', url)),
    }

# build feature dataframe
features = pd.DataFrame([extract_features_from_url(u) for u in data["url"]])

# normalize labels (accept 'safe'/'phishing' or numerics)
def to_label(v):
    s = str(v).strip().lower()
    if s in ("phishing", "phish", "malicious", "1", "true", "yes"):
        return 1
    return 0

labels = data["label"].apply(to_label)

# train/test split
X_train, X_test, y_train, y_test = train_test_split(features, labels, test_size=0.2, random_state=42)

# train model
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# evaluate
y_pred = model.predict(X_test)
acc = accuracy_score(y_test, y_pred)
print(f"✅ Model trained. Test accuracy: {acc * 100:.2f}%")

# save model with joblib
joblib.dump(model, "phish_model.pkl")
print("💾 Saved model to phish_model.pkl")
