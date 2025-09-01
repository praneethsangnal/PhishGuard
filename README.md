# 🛡️ PhishGuard – Phishing URL Detection

PhishGuard is a **machine learning–powered phishing URL detector** built with **Flask**.  
It lets users input any URL and predicts whether it's **legitimate** or **phishing**, along with a risk score and reasons.

---

## 📌 Features
✅ **URL Risk Analysis** – Detects phishing and suspicious websites.  
✅ **Risk Scoring** – Shows High / Medium / Low risk with percentage.  
✅ **Explainable Results** – Lists indicators that triggered the prediction.  
✅ **Simple Web Interface** – Easy-to-use form built with Bootstrap.  

---

## 📂 Project Structure

```bash
phishguard/
├── app.py              # Flask application entry point
├── detector.py         # URL feature extraction + ML model loading
├── model.pkl           # Pre-trained RandomForestClassifier model
├── requirements.txt    # Python dependencies
├── templates/
│   └── index.html      # Frontend UI (HTML template)
└── README.md           # This file

⚙️ Installation & Setup

1️⃣ Clone the Repository
bash
Copy code
git clone https://github.com/YOUR_USERNAME/phishguard.git
cd phishguard

2️⃣ Create a Virtual Environment
bash
Copy code
python -m venv venv
# Activate it:
venv\Scripts\activate       # On Windows
source venv/bin/activate    # On Mac/Linux

3️⃣ Install Dependencies
bash
Copy code
pip install -r requirements.txt

4️⃣ Run the Application
bash
Copy code
python app.py
Now open your browser and visit:

cpp
Copy code
http://127.0.0.1:5000

🧪 Example Test URLs
URL	Expected Result
https://www.google.com	✅ Low Risk (Safe)
http://update-security-login.com	❌ High Risk (Phishing)
https://github.com	✅ Low Risk (Safe)
http://paypal-secure-login.xyz	❌ High Risk (Suspicious)

🌐 Deployment
You can deploy this project easily using free hosting services like:

Render – Recommended (free tier available)

Railway

You just need to add:

requirements.txt (already present)

Procfile with:

makefile
Copy code
web: python app.py



🤝 Contributing
Pull requests and feature suggestions are welcome!

Fork the repo

Create your feature branch (git checkout -b feature-name)

Commit changes (git commit -m "Added feature")

Push and open a Pull Request

📜 License
This project is licensed under the MIT License – free to use and modify.

💡 Future Improvements
✅ Add live blacklist/whitelist check (Google Safe Browsing API)

✅ Improve UI with more detailed analytics

✅ Deploy to a public URL for easy access

✅ Add support for batch URL scanning
