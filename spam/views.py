import pickle
import re
import os
from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json

# ─────────────────────────────────────────────
# Load model and vectorizer once at startup
# ─────────────────────────────────────────────
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

model      = pickle.load(open(os.path.join(BASE_DIR, 'model.pkl'), 'rb'))
vectorizer = pickle.load(open(os.path.join(BASE_DIR, 'vectorizer.pkl'), 'rb'))


def clean_text(text):
    text = text.lower()
    text = re.sub(r'http\S+|www\S+', '', text)
    text = re.sub(r'\S+@\S+', '', text)
    text = re.sub(r'[^a-z\s]', '', text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text


# ─────────────────────────────────────────────
# Views
# ─────────────────────────────────────────────
def index(request):
    """Render the main page."""
    return render(request, 'spam/index.html')


@csrf_exempt
def predict(request):
    """API endpoint — accepts POST with email text, returns prediction."""
    if request.method == 'POST':
        try:
            body    = json.loads(request.body)
            message = body.get('message', '').strip()

            if not message:
                return JsonResponse({'error': 'No message provided.'}, status=400)

            cleaned  = clean_text(message)
            vec      = vectorizer.transform([cleaned])
            pred     = model.predict(vec)[0]
            proba    = model.predict_proba(vec)[0]

            spam_prob = round(float(max(proba)) * 100, 2)

            return JsonResponse({
                'prediction': pred.upper(),       # 'SPAM' or 'HAM'
                'confidence': spam_prob,
                'is_spam':    pred.lower() == 'spam'
            })

        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)

    return JsonResponse({'error': 'Only POST allowed.'}, status=405)