"""
Centralized configuration settings
"""
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class Config:
    """Application configuration"""
    
    # Security
    API_KEYS = os.getenv("API_KEYS", "").split(",")
    API_KEYS = [key.strip() for key in API_KEYS if key.strip()]
    
    # CORS
    ALLOWED_ORIGINS = os.getenv("ALLOWED_ORIGINS", "*")
    if ALLOWED_ORIGINS != "*":
        ALLOWED_ORIGINS = [origin.strip() for origin in ALLOWED_ORIGINS.split(",")]
    
    # Server
    PORT = int(os.getenv("PORT", 8000))
    FLASK_ENV = os.getenv("FLASK_ENV", "production")
    DEBUG = FLASK_ENV == "development"
    
    # TensorFlow
    TF_CPP_MIN_LOG_LEVEL = os.getenv("TF_CPP_MIN_LOG_LEVEL", "2")
    
    # Image Processing
    MAX_IMAGE_SIZE_MB = int(os.getenv("MAX_IMAGE_SIZE_MB", 10))
    MAX_IMAGE_SIZE_BYTES = MAX_IMAGE_SIZE_MB * 1024 * 1024
    ALLOWED_IMAGE_FORMATS = ["JPEG", "JPG", "PNG", "RGB"]
    
    # Models Configuration
    MODELS = {
        "plant-disease": {
            "path": os.getenv("MODEL_PATH_PLANT_DISEASE", "models/imageModel/model.h5"),
            "input_size": (224, 224),
            "classes": [
                "bacterial", 
                "fungal", 
                "Healthy", 
                "nitrogen_deficient",
                "phosphorus_deficient", 
                "potassium_deficient"
            ],
            "description": "Plant disease classification model",
            "type": "image_classification"
        },
        "lstm-prediction": {
            "path": os.getenv("MODEL_PATH_LSTM", "models/prediccionModel/modelo_lstm_prediccion_168h.h5"),
            "scaler_path": os.getenv("SCALER_PATH_LSTM", "models/prediccionModel/scaler_lstm_168h.pkl"),
            "window_size": 168,  # 1 semana de lecturas (7 días × 24 horas)
            "forecast_horizon": 168,  # Predice 1 semana adelante (7 días × 24 horas)
            "features": ["temperatura", "humedad"],
            "description": "LSTM time-series prediction for temperature and humidity (weekly forecast)",
            "type": "time_series"
        }
    }
    
    @classmethod
    def validate(cls):
        """Validate configuration"""
        errors = []
        
        if not cls.API_KEYS:
            errors.append("No API keys configured. Set API_KEYS environment variable.")
        
        for model_name, model_config in cls.MODELS.items():
            if not os.path.exists(model_config["path"]):
                errors.append(f"Model file not found: {model_config['path']} for {model_name}")
        
        return errors
