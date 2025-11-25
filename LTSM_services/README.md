# Plant Disease Prediction API v2.0

A Flask-based REST API for plant disease prediction using TensorFlow models. Supports multiple models, API key authentication, and CORS security.

> **Integration Note**: This service is designed to be consumed by the [Lettucecurity Backend](../backend) to provide AI-powered analysis for the main application.

## Features

- 🔐 **API Key Authentication** - Secure endpoints with API key validation
- 🌐 **CORS Support** - Configurable cross-origin resource sharing
- 🤖 **Multi-Model Support** - Easy to add and manage multiple ML models
- 📦 **Modular Architecture** - Clean separation of concerns
- 🚀 **Lazy Loading** - Models load on-demand for faster startup
- 📊 **Health Monitoring** - Endpoints to check service and model status

## Project Structure

```
pythoService/
├── app.py                    # Application entry point
├── config/
│   ├── __init__.py
│   └── settings.py          # Centralized configuration
├── middleware/
│   ├── __init__.py
│   ├── auth.py              # API key authentication
│   └── cors.py              # CORS configuration
├── services/
│   ├── __init__.py
│   ├── model_manager.py     # ML model management
│   └── image_processor.py   # Image processing
├── routes/
│   ├── __init__.py
│   ├── health.py            # Health check endpoints
│   └── predictions.py       # Prediction endpoints
├── utils/
│   ├── __init__.py
│   └── validators.py        # Input validators
├── models/
│   ├── imageModel/          # Plant disease model
│   └── prediccionModel/     # Secondary model
├── .env                     # Environment variables (create from .env.example)
├── .env.example             # Environment template
├── requirements.txt         # Python dependencies
└── README.md               # This file
```

## Setup

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure Environment

Copy `.env.example` to `.env` and configure:

```bash
cp .env.example .env
```

Edit `.env` with your settings:

```env
# Generate secure API keys
API_KEYS=your-secret-key-1,your-secret-key-2

# Set allowed origins
ALLOWED_ORIGINS=https://yourdomain.com

# Configure model paths (defaults are fine if using standard structure)
MODEL_PATH_PLANT_DISEASE=models/imageModel/model.h5
MODEL_PATH_PREDICTION=models/prediccionModel/model.h5
```

### 3. Run the Server

**Development:**

```bash
python app.py
```

**Production (with Gunicorn):**

```bash
gunicorn --bind 0.0.0.0:8000 --workers 1 --threads 2 --timeout 120 app:app
```

## API Documentation

### Authentication

All prediction endpoints require an API key in the request header:

```
X-API-Key: your-secret-api-key
```

### Endpoints

#### Health Check (No Auth)

**GET /**

```bash
curl http://localhost:8000/
```

**GET /health**

```bash
curl http://localhost:8000/health
```

#### List Models (Auth Required)

**GET /api/models**

```bash
curl http://localhost:8000/api/models \
  -H "X-API-Key: your-secret-key"
```

#### Predict (Auth Required)

**POST /api/predict/{model_name}**

Available models:

- `plant-disease` - Plant disease classification
- `prediction-model` - Secondary prediction model

**Request with Base64 Image:**

```bash
curl -X POST http://localhost:8000/api/predict/plant-disease \
  -H "X-API-Key: your-secret-key" \
  -H "Content-Type: application/json" \
  -d '{
    "image": "data:image/jpeg;base64,/9j/4AAQSkZJRg..."
  }'
```

**Request with Image URL:**

```bash
curl -X POST http://localhost:8000/api/predict/plant-disease \
  -H "X-API-Key: your-secret-key" \
  -H "Content-Type: application/json" \
  -d '{
    "image_url": "https://example.com/plant-image.jpg"
  }'
```

**Response:**

```json
{
  "success": true,
  "model": "plant-disease",
  "predicted_class": "bacterial",
  "confidence": 0.95,
  "all_predictions": {
    "bacterial": 0.95,
    "fungal": 0.02,
    "Healthy": 0.01,
    "nitrogen_deficient": 0.01,
    "phosphorus_deficient": 0.005,
    "potassium_deficient": 0.005
  }
}
```

#### Legacy Endpoint (Auth Required)

**POST /predict**

Redirects to `plant-disease` model for backward compatibility.

## Adding New Models

1. **Add model file** to `models/` directory

2. **Update configuration** in `config/settings.py`:

```python
MODELS = {
    "your-model-name": {
        "path": "models/your-model/model.h5",
        "input_size": (224, 224),
        "classes": ["class1", "class2", "class3"],
        "description": "Your model description"
    }
}
```

3. **Use the model**:

```bash
curl -X POST http://localhost:8000/api/predict/your-model-name \
  -H "X-API-Key: your-key" \
  -d '{"image": "..."}'
```

## Deployment

### Railway

The project includes `railway.json` and `Procfile` for Railway deployment.

**Environment Variables to Set:**

- `API_KEYS`
- `ALLOWED_ORIGINS`
- `PORT` (auto-set by Railway)

### Docker (Optional)

```dockerfile
FROM python:3.11-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["gunicorn", "--bind", "0.0.0.0:8000", "--workers", "1", "--threads", "2", "--timeout", "120", "app:app"]
```

## Security Best Practices

1. **Never commit `.env`** - It's in `.gitignore`
2. **Use strong API keys** - Generate with `openssl rand -hex 32`
3. **Whitelist CORS origins** - Don't use `*` in production
4. **Use HTTPS** - Always in production
5. **Rotate API keys** - Regularly update keys

## Troubleshooting

### Models not loading

Check:

- Model files exist at specified paths
- Paths in `.env` are correct
- TensorFlow version compatibility

### Authentication failing

Check:

- `X-API-Key` header is included
- API key matches one in `API_KEYS` env variable
- No extra spaces in API keys

### CORS errors

Check:

- Origin is in `ALLOWED_ORIGINS`
- Using correct HTTP methods
- Headers are properly configured

## License

MIT
