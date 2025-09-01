# detector.py
import re
import joblib
import pandas as pd
import tldextract

# load model
try:
    model = joblib.load("phish_model.pkl")
except Exception:
    model = None

def normalize_url(url: str) -> str:
    url = str(url).strip()
    if not url.startswith(("http://", "https://")):
        url = "http://" + url
    return url

def extract_features_df(url: str) -> pd.DataFrame:
    url = normalize_url(url)
    ext = tldextract.extract(url)
    domain = ext.domain or ""
    features = {
        "url_length": len(url),
        "num_hyphen": url.count('-'),
        "num_at": url.count('@'),
        "num_question": url.count('?'),
        "num_equal": url.count('='),
        "num_dots": url.count('.'),
        "num_digits": len(re.findall(r'\d', url)),
    }
    return pd.DataFrame([features])

def rule_based_reasons(url: str):
    reasons = []
    if '@' in url:
        reasons.append("Contains '@' sign (possible redirection)")
    if url.count('-') >= 2:
        reasons.append("Multiple hyphens in domain")
    if len(url) > 90:
        reasons.append("Very long URL")
    return reasons

def analyze_url(url: str) -> dict:
    url_norm = normalize_url(url)
    reasons = rule_based_reasons(url_norm)

    result = {
        "score": 0.0,
        "risk_band": "Low",
        "reasons": reasons,
        "prediction": None
    }

    if model is None:
        # model not available -> rely on rules only
        result["score"] = 0.0
        result["risk_band"] = "High" if reasons else "Low"
        result["prediction"] = 1 if reasons else 0
        return result

    try:
        X = extract_features_df(url_norm)
        prob = model.predict_proba(X)[0][1] * 100.0  # probability of phishing
        pred = int(prob >= 50.0)
        result["score"] = round(prob, 2)
        if prob >= 70:
            result["risk_band"] = "High"
        elif prob >= 40:
            result["risk_band"] = "Medium"
        else:
            result["risk_band"] = "Low"
        result["prediction"] = pred
    except Exception as e:
        # if predict fails, fallback to rules
        result["reason_error"] = str(e)
        result["score"] = 0.0
        result["risk_band"] = "High" if reasons else "Low"
        result["prediction"] = 1 if reasons else 0

    return result

# quick CLI helper
if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        print("Usage: python detector.py <url>")
    else:
        res = analyze_url(sys.argv[1])
        print(res)
