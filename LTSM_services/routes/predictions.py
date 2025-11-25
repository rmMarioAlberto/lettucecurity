"""
Prediction endpoints
"""
from flask import Blueprint, request, jsonify
from middleware.auth import require_api_key
from services.model_manager import ModelManager
from services.image_processor import ImageProcessor
from services.lstm_predictor import LSTMPredictor
from utils.validators import validate_image_data
from config.settings import Config

predictions_bp = Blueprint('predictions', __name__)
model_manager = ModelManager()
lstm_predictor = LSTMPredictor()

@predictions_bp.route('/api/models', methods=['GET'])
@require_api_key
def list_models():
    """
    List all available models
    
    Headers:
        X-API-Key: Your API key
    """
    try:
        models_info = model_manager.list_models()
        
        return jsonify({
            "success": True,
            "models": models_info
        })
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500

@predictions_bp.route('/api/predict/<model_name>', methods=['POST'])
@require_api_key
def predict(model_name):
    """
    Run prediction using specified model
    
    Args:
        model_name: Name of the model to use
        
    Headers:
        X-API-Key: Your API key
        Content-Type: application/json
        
    Body:
        {
            "image": "base64_string",  // or
            "image_url": "https://..."
        }
    """
    try:
        # Validate model exists
        if model_name not in Config.MODELS:
            return jsonify({
                "success": False,
                "error": f"Unknown model: {model_name}",
                "available_models": list(Config.MODELS.keys())
            }), 404
        
        # Get request data
        data = request.get_json()
        
        # Validate image data
        is_valid, error = validate_image_data(data)
        if not is_valid:
            return jsonify({
                "success": False,
                "error": error
            }), 400
        
        # Process image
        print(f"[API] Processing image for model '{model_name}'")
        img_array = ImageProcessor.process_request_image(data, model_name)
        
        # Run prediction
        print(f"[API] Running prediction with '{model_name}'")
        result = model_manager.predict(model_name, img_array)
        
        return jsonify({
            "success": True,
            **result
        })
        
    except ValueError as e:
        print(f"[API] Validation error: {str(e)}")
        return jsonify({
            "success": False,
            "error": str(e)
        }), 400
        
    except Exception as e:
        print(f"[API] Error processing prediction: {str(e)}")
        import traceback
        traceback.print_exc()
        return jsonify({
            "success": False,
            "error": f"Error processing prediction: {str(e)}"
        }), 500

# Convenience endpoints for specific models
@predictions_bp.route('/api/predict/plant-disease', methods=['POST'])
@require_api_key
def predict_plant_disease():
    """Convenience endpoint for plant disease prediction"""
    return predict('plant-disease')

@predictions_bp.route('/api/predict/prediction-model', methods=['POST'])
@require_api_key
def predict_secondary_model():
    """Convenience endpoint for secondary prediction model"""
    return predict('prediction-model')

# LSTM Time-Series Prediction Endpoint
@predictions_bp.route('/api/predict/lstm', methods=['POST'])
@require_api_key
def predict_lstm():
    """
    LSTM time-series prediction for temperature and humidity
    
    Headers:
        X-API-Key: Your API key
        Content-Type: application/json
        
    Body:
        {
            "historical_data": [
                {"temperatura": 22.5, "humedad": 63},
                {"temperatura": 23.0, "humedad": 60},
                ... (20 readings total)
            ]
        }
    
    Returns:
        {
            "success": true,
            "temperatura_predicha": 21.8,
            "humedad_predicha": 58.5,
            "confianza_temperatura": 0.85,
            "confianza_humedad": 0.82,
            "dias_adelante": 5,
            "estadisticas_historicas": {...}
        }
    """
    try:
        # Get request data
        data = request.get_json()
        
        if not data:
            return jsonify({
                "success": False,
                "error": "No JSON data received"
            }), 400
        
        if "historical_data" not in data:
            return jsonify({
                "success": False,
                "error": "Missing 'historical_data' field",
                "example": {
                    "historical_data": [
                        {"temperatura": 22.5, "humedad": 63},
                        {"temperatura": 23.0, "humedad": 60}
                    ]
                }
            }), 400
        
        historical_data = data["historical_data"]
        
        print(f"[API] Processing LSTM prediction with {len(historical_data)} readings")
        
        # Make prediction
        result = lstm_predictor.predict(historical_data)
        
        return jsonify({
            "success": True,
            "model": "lstm-prediction",
            **result
        })
        
    except ValueError as e:
        print(f"[API] Validation error: {str(e)}")
        return jsonify({
            "success": False,
            "error": str(e)
        }), 400
        
    except Exception as e:
        print(f"[API] Error processing LSTM prediction: {str(e)}")
        import traceback
        traceback.print_exc()
        return jsonify({
            "success": False,
            "error": f"Error processing prediction: {str(e)}"
        }), 500

# Legacy endpoint for backward compatibility (optional)
@predictions_bp.route('/predict', methods=['POST'])
@require_api_key
def predict_legacy():
    """
    Legacy prediction endpoint (redirects to plant-disease model)
    
    Deprecated: Use /api/predict/plant-disease instead
    """
    return predict('plant-disease')
