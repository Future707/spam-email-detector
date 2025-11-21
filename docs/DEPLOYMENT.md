# Deployment Guide

How to deploy the Spam Email Detector in production environments.

## Table of Contents

1. [Flask Web API](#flask-web-api)
2. [FastAPI](#fastapi)
3. [Docker Deployment](#docker-deployment)
4. [Cloud Deployment](#cloud-deployment)
5. [Performance Optimization](#performance-optimization)

## Flask Web API

Create a simple REST API using Flask.

### Step 1: Install Flask

```bash
pip install flask flask-cors
```

### Step 2: Create `app.py`

```python
from flask import Flask, request, jsonify
from flask_cors import CORS
from spam_detector import SpamEmailDetector
import os

app = Flask(__name__)
CORS(app)

# Initialize detector
detector = SpamEmailDetector()

# Load model on startup
if os.path.exists('spam.csv'):
    df = detector.load_data('spam.csv')
    df = detector.preprocess_data(df)
    detector.prepare_sequences(df['cleaned_text'].values)

if os.path.exists('spam_detector_model.h5'):
    detector.load_model('spam_detector_model.h5')
    print("Model loaded successfully!")
else:
    print("Warning: Model not found!")

@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({'status': 'healthy', 'model_loaded': detector.model is not None})

@app.route('/predict', methods=['POST'])
def predict():
    """Prediction endpoint"""
    try:
        data = request.get_json()

        if 'text' not in data:
            return jsonify({'error': 'No text provided'}), 400

        text = data['text']
        label, confidence = detector.predict(text)

        return jsonify({
            'text': text,
            'label': label,
            'confidence': float(confidence),
            'is_spam': label == 'SPAM'
        })

    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/batch-predict', methods=['POST'])
def batch_predict():
    """Batch prediction endpoint"""
    try:
        data = request.get_json()

        if 'texts' not in data:
            return jsonify({'error': 'No texts provided'}), 400

        texts = data['texts']
        results = []

        for text in texts:
            label, confidence = detector.predict(text)
            results.append({
                'text': text,
                'label': label,
                'confidence': float(confidence),
                'is_spam': label == 'SPAM'
            })

        return jsonify({'predictions': results})

    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)
```

### Step 3: Run the API

```bash
python app.py
```

### Step 4: Test the API

```bash
# Health check
curl http://localhost:5000/health

# Single prediction
curl -X POST http://localhost:5000/predict \
  -H "Content-Type: application/json" \
  -d '{"text": "Win a free iPhone now!"}'

# Batch prediction
curl -X POST http://localhost:5000/batch-predict \
  -H "Content-Type: application/json" \
  -d '{"texts": ["Win free money!", "Meeting at 3pm"]}'
```

## FastAPI

Modern, fast API framework with automatic documentation.

### Step 1: Install FastAPI

```bash
pip install fastapi uvicorn pydantic
```

### Step 2: Create `main.py`

```python
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List
from spam_detector import SpamEmailDetector
import os

app = FastAPI(title="Spam Detector API", version="1.0.0")

# Models
class TextInput(BaseModel):
    text: str

class BatchTextInput(BaseModel):
    texts: List[str]

class PredictionOutput(BaseModel):
    text: str
    label: str
    confidence: float
    is_spam: bool

class BatchPredictionOutput(BaseModel):
    predictions: List[PredictionOutput]

# Initialize detector
detector = SpamEmailDetector()

@app.on_event("startup")
async def startup_event():
    """Load model on startup"""
    if os.path.exists('spam.csv'):
        df = detector.load_data('spam.csv')
        df = detector.preprocess_data(df)
        detector.prepare_sequences(df['cleaned_text'].values)

    if os.path.exists('spam_detector_model.h5'):
        detector.load_model('spam_detector_model.h5')
        print("Model loaded successfully!")
    else:
        print("Warning: Model not found!")

@app.get("/health")
async def health():
    """Health check endpoint"""
    return {"status": "healthy", "model_loaded": detector.model is not None}

@app.post("/predict", response_model=PredictionOutput)
async def predict(input_data: TextInput):
    """Predict if text is spam"""
    try:
        label, confidence = detector.predict(input_data.text)
        return PredictionOutput(
            text=input_data.text,
            label=label,
            confidence=float(confidence),
            is_spam=label == 'SPAM'
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/batch-predict", response_model=BatchPredictionOutput)
async def batch_predict(input_data: BatchTextInput):
    """Batch prediction"""
    try:
        results = []
        for text in input_data.texts:
            label, confidence = detector.predict(text)
            results.append(PredictionOutput(
                text=text,
                label=label,
                confidence=float(confidence),
                is_spam=label == 'SPAM'
            ))
        return BatchPredictionOutput(predictions=results)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
```

### Step 3: Run FastAPI

```bash
uvicorn main:app --reload
```

### Step 4: Access Documentation

- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Docker Deployment

### Step 1: Create `Dockerfile`

```dockerfile
FROM python:3.10-slim

WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Download NLTK data
RUN python -c "import nltk; nltk.download('stopwords')"

# Copy project files
COPY spam_detector.py .
COPY spam.csv .
COPY spam_detector_model.h5 .
COPY app.py .

# Expose port
EXPOSE 5000

# Run application
CMD ["python", "app.py"]
```

### Step 2: Create `docker-compose.yml`

```yaml
version: '3.8'

services:
  spam-detector:
    build: .
    ports:
      - "5000:5000"
    environment:
      - PYTHONUNBUFFERED=1
    volumes:
      - ./logs:/app/logs
    restart: unless-stopped
```

### Step 3: Build and Run

```bash
# Build image
docker build -t spam-detector .

# Run container
docker run -p 5000:5000 spam-detector

# Or use docker-compose
docker-compose up -d
```

## Cloud Deployment

### AWS Elastic Beanstalk

1. Install EB CLI:
```bash
pip install awsebcli
```

2. Initialize EB:
```bash
eb init -p python-3.10 spam-detector
```

3. Create environment:
```bash
eb create spam-detector-env
```

4. Deploy:
```bash
eb deploy
```

### Google Cloud Run

1. Create `Dockerfile` (see above)

2. Build and push:
```bash
gcloud builds submit --tag gcr.io/PROJECT-ID/spam-detector
```

3. Deploy:
```bash
gcloud run deploy spam-detector \
  --image gcr.io/PROJECT-ID/spam-detector \
  --platform managed \
  --region us-central1 \
  --allow-unauthenticated
```

### Heroku

1. Create `Procfile`:
```
web: gunicorn app:app
```

2. Create `runtime.txt`:
```
python-3.10.9
```

3. Deploy:
```bash
heroku create spam-detector-app
git push heroku main
```

## Performance Optimization

### 1. Model Optimization

Convert to TensorFlow Lite for faster inference:

```python
import tensorflow as tf

# Convert model
converter = tf.lite.TFLiteConverter.from_keras_model(detector.model)
converter.optimizations = [tf.lite.Optimize.DEFAULT]
tflite_model = converter.convert()

# Save
with open('spam_detector.tflite', 'wb') as f:
    f.write(tflite_model)
```

### 2. Caching

Use Redis for caching predictions:

```python
import redis
import json

redis_client = redis.Redis(host='localhost', port=6379, db=0)

def predict_with_cache(text):
    # Check cache
    cached = redis_client.get(text)
    if cached:
        return json.loads(cached)

    # Predict
    label, confidence = detector.predict(text)
    result = {'label': label, 'confidence': float(confidence)}

    # Cache result (expire in 1 hour)
    redis_client.setex(text, 3600, json.dumps(result))

    return result
```

### 3. Load Balancing

Use Nginx as reverse proxy:

```nginx
upstream spam_detector {
    server localhost:5000;
    server localhost:5001;
    server localhost:5002;
}

server {
    listen 80;

    location / {
        proxy_pass http://spam_detector;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

### 4. Async Processing

Use Celery for background tasks:

```python
from celery import Celery

app = Celery('tasks', broker='redis://localhost:6379/0')

@app.task
def predict_async(text):
    label, confidence = detector.predict(text)
    return {'label': label, 'confidence': float(confidence)}
```

## Monitoring

### Health Check Endpoint

```python
@app.route('/metrics')
def metrics():
    return jsonify({
        'total_predictions': prediction_count,
        'average_confidence': avg_confidence,
        'uptime': uptime_seconds,
        'memory_usage': memory_usage_mb
    })
```

### Logging

```python
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('app.log'),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)

@app.route('/predict', methods=['POST'])
def predict():
    logger.info(f"Received prediction request")
    # ... prediction logic
    logger.info(f"Prediction: {label} ({confidence})")
```

## Security

### API Authentication

```python
from functools import wraps
from flask import request

def require_api_key(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        api_key = request.headers.get('X-API-Key')
        if api_key != os.environ.get('API_KEY'):
            return jsonify({'error': 'Invalid API key'}), 401
        return f(*args, **kwargs)
    return decorated_function

@app.route('/predict', methods=['POST'])
@require_api_key
def predict():
    # ... prediction logic
```

### Rate Limiting

```python
from flask_limiter import Limiter

limiter = Limiter(app, key_func=lambda: request.remote_addr)

@app.route('/predict', methods=['POST'])
@limiter.limit("10 per minute")
def predict():
    # ... prediction logic
```

---

For more deployment options, consult the documentation of your preferred platform.
