"""
Plant Disease Prediction API - Refactored Version 2.0
Main application entry point
"""
import os
import sys
import tensorflow as tf
from flask import Flask

# Configure TensorFlow
os.environ['TF_CPP_MIN_LOG_LEVEL'] = os.getenv('TF_CPP_MIN_LOG_LEVEL', '2')

# Import configuration
from config.settings import Config

# Import middleware
from middleware.cors import setup_cors

# Import routes
from routes.health import health_bp
from routes.predictions import predictions_bp

# Import services (to initialize)
from services.model_manager import ModelManager

def create_app():
    """
    Application factory
    
    Returns:
        Flask: Configured Flask application
    """
    app = Flask(__name__)
    
    # Load configuration
    app.config.from_object(Config)
    
    print("[STARTUP] Plant Disease Prediction API v2.0")
    print(f"[STARTUP] TensorFlow version: {tf.__version__}")
    print(f"[STARTUP] Python version: {sys.version}")
    
    # Validate configuration
    config_errors = Config.validate()
    if config_errors:
        print("[WARNING] Configuration issues detected:")
        for error in config_errors:
            print(f"  - {error}")
    
    # Setup CORS
    setup_cors(app)
    
    # Register blueprints
    app.register_blueprint(health_bp)
    app.register_blueprint(predictions_bp)
    
    print("[STARTUP] Routes registered:")
    print("  - GET  /              (health check)")
    print("  - GET  /health        (detailed health)")
    print("  - GET  /api/models    (list models) [AUTH]")
    print("  - POST /api/predict/<model_name> [AUTH]")
    print("  - POST /predict       (legacy) [AUTH]")
    
    # Initialize model manager
    model_manager = ModelManager()
    print("[STARTUP] Model manager initialized")
    
    # Optionally preload models
    preload = os.getenv("PRELOAD_MODELS", "false").lower() == "true"
    if preload:
        print("[STARTUP] Preloading models...")
        for model_name in Config.MODELS.keys():
            model_manager.load_model(model_name)
    else:
        print("[STARTUP] Models will be loaded on first use (lazy loading)")
    
    print("[STARTUP] ✓ Application ready")
    
    return app

# Create application instance
app = create_app()

if __name__ == "__main__":
    print("[MAIN] Starting development server...")
    port = Config.PORT
    app.run(host="0.0.0.0", port=port, debug=Config.DEBUG)