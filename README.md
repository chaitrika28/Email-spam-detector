# 📧 Email Spam Detector

A machine learning web application that detects spam emails using **Naive Bayes** classification and **TF-IDF** vectorization, served through a **Django** backend.

---

## 🚀 Demo

> Paste any email content → Get instant spam/ham prediction with confidence score.

![Email Spam Detector](https://img.shields.io/badge/Status-Active-brightgreen) ![Python](https://img.shields.io/badge/Python-3.12-blue) ![Django](https://img.shields.io/badge/Django-Backend-green) ![scikit-learn](https://img.shields.io/badge/scikit--learn-ML-orange)

---

## 🧠 How It Works

```
Email Text  →  Text Cleaning  →  TF-IDF Vectorization  →  Naive Bayes Model  →  Spam / Ham
```

1. User pastes email content into the web interface
2. Text is cleaned (URLs, special characters, email addresses removed)
3. TF-IDF converts text into numerical features (bigrams, 10,000 max features)
4. Trained Multinomial Naive Bayes model predicts spam or ham
5. Result shown with confidence percentage

---

## 🛠️ Tech Stack

| Layer       | Technology                        |
|-------------|-----------------------------------|
| Backend     | Django                            |
| ML Model    | scikit-learn — Multinomial Naive Bayes |
| Vectorizer  | TF-IDF (bigrams, 10k features)    |
| Dataset     | Kaggle Email Spam Dataset         |
| Frontend    | HTML, CSS, Vanilla JavaScript     |
| Storage     | Pickle (.pkl)                     |

---

## 📁 Project Structure

```
spamproject/
├── spam/                        # Django app
│   ├── views.py                 # Prediction logic + API endpoint
│   ├── urls.py                  # App-level routes
│   └── templates/
│       └── spam/
│           └── index.html       # Frontend UI
├── spamproject/
│   ├── settings.py
│   └── urls.py                  # Project-level routes
├── model.pkl                    # Trained Naive Bayes model
├── vectorizer.pkl               # Fitted TF-IDF vectorizer
├── Featureextr.py               # Model training script
└── manage.py
```

---

## ⚙️ Run Locally

**1. Clone the repository**
```bash
git clone https://github.com/chaitrika28/Email-spam-detector.git
cd Email-spam-detector
```

**2. Install dependencies**
```bash
pip install django scikit-learn pandas
```

**3. Run the server**
```bash
python manage.py runserver
```

**4. Open in browser**
```
http://127.0.0.1:8000
```
3. New `model.pkl` and `vectorizer.pkl` will be generated automatically

## 📊 Model Performance

| Metric    | Score  |
|-----------|--------|
| Accuracy  | ~97%   |
| Precision | ~96%   |
| Recall    | ~95%   |

> Results may vary slightly depending on dataset and train/test split.

---

## 📌 API Endpoint

**POST** `/predict/`

Request body:
```json
{
  "message": "Congratulations! You have won a free prize. Click here now."
}
```

Response:
```json
{
  "prediction": "SPAM",
  "confidence": 98.5,
  "is_spam": true
}
🙋‍♀️ Author

**Chaitrika**
[GitHub](https://github.com/chaitrika28)
