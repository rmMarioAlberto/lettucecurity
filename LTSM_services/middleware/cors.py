"""
CORS configuration
"""
from flask_cors import CORS
from config.settings import Config

def setup_cors(app):
    """
    Configure CORS for the Flask application
    
    Args:
        app: Flask application instance
    """
    cors_config = {
        "origins": Config.ALLOWED_ORIGINS,
        "methods": ["GET", "POST", "OPTIONS"],
        "allow_headers": [
            "Content-Type",
            "X-API-Key",
            "Authorization"
        ],
        "expose_headers": ["Content-Type"],
        "supports_credentials": False,
        "max_age": 3600
    }
    
    CORS(app, resources={r"/*": cors_config})
    
    print(f"[CORS] Configured with origins: {Config.ALLOWED_ORIGINS}")
    
    return app
