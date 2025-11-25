"""
Health check endpoints
"""
from flask import Blueprint, jsonify
import os
from services.model_manager import ModelManager

health_bp = Blueprint('health', __name__)
model_manager = ModelManager()

@health_bp.route('/', methods=['GET'])
def root():
    """Basic health check"""
    return jsonify({
        "status": "online",
        "service": "Plant Disease Prediction API",
        "version": "2.0.0"
    })

@health_bp.route('/health', methods=['GET'])
def health_check():
    """Detailed health check with model status"""
    models_info = model_manager.list_models()
    
    # Check if all models exist
    all_models_exist = all(info["exists"] for info in models_info.values())
    
    status = "healthy" if all_models_exist else "degraded"
    
    return jsonify({
        "status": status,
        "service": "Plant Disease Prediction API",
        "version": "2.0.0",
        "models": models_info,
        "environment": {
            "pwd": os.getcwd(),
            "python_version": os.sys.version
        }
    })
