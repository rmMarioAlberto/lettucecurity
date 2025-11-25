"""
LSTM Predictor Service
Handles time-series predictions for temperature and humidity
"""
import os
import numpy as np
import joblib
import tensorflow as tf
from config.settings import Config

class LSTMPredictor:
    """
    Service for LSTM time-series predictions
    Requires historical data windows to predict future temperature and humidity
    """
    
    def __init__(self):
        """Initialize LSTM predictor"""
        self.model = None
        self.scaler = None
        self.model_config = Config.MODELS.get("lstm-prediction")
        
        if not self.model_config:
            raise ValueError("LSTM prediction model not configured")
        
        self.window_size = self.model_config["window_size"]
        self.features = self.model_config["features"]
    
    def load_model(self):
        """Load LSTM model and scaler"""
        if self.model is not None and self.scaler is not None:
            print("[LSTMPredictor] Model and scaler already loaded")
            return True
        
        try:
            model_path = self.model_config["path"]
            scaler_path = self.model_config["scaler_path"]
            
            print(f"[LSTMPredictor] Loading model from {model_path}")
            print(f"[LSTMPredictor] Loading scaler from {scaler_path}")
            
            # Check files exist
            if not os.path.exists(model_path):
                print(f"[LSTMPredictor] Error: Model file not found at {model_path}")
                return False
            
            if not os.path.exists(scaler_path):
                print(f"[LSTMPredictor] Error: Scaler file not found at {scaler_path}")
                return False
            
            # Load model with custom objects to handle Keras compatibility
            # The model was trained with 'mse' loss which needs to be explicitly provided
            custom_objects = {
                'mse': tf.keras.losses.MeanSquaredError()
            }
            
            self.model = tf.keras.models.load_model(
                model_path,
                custom_objects=custom_objects,
                compile=False  # Skip compilation, we're only using for inference
            )
            
            # Recompile with proper loss function for consistency
            self.model.compile(
                optimizer='adam',
                loss='mse'
            )
            
            self.scaler = joblib.load(scaler_path)
            
            print("[LSTMPredictor] ✓ Model and scaler loaded successfully")
            return True
            
        except Exception as e:
            print(f"[LSTMPredictor] Error loading model: {str(e)}")
            import traceback
            traceback.print_exc()
            return False
    
    def validate_input(self, data):
        """
        Validate input data for LSTM prediction
        
        Args:
            data: List of dictionaries with temperatura and humedad
            
        Returns:
            tuple: (is_valid, error_message, processed_data)
        """
        if not isinstance(data, list):
            return False, "Input must be a list of historical readings", None
        
        if len(data) != self.window_size:
            return False, f"Input must contain exactly {self.window_size} historical readings", None
        
        # Extract and validate features
        processed = []
        for i, reading in enumerate(data):
            if not isinstance(reading, dict):
                return False, f"Reading {i+1} must be a dictionary", None
            
            if "temperatura" not in reading or "humedad" not in reading:
                return False, f"Reading {i+1} must contain 'temperatura' and 'humedad'", None
            
            try:
                temp = float(reading["temperatura"])
                hum = float(reading["humedad"])
                
                # Basic validation
                if temp < -50 or temp > 60:
                    return False, f"Reading {i+1}: Temperature out of valid range (-50 to 60°C)", None
                
                if hum < 0 or hum > 100:
                    return False, f"Reading {i+1}: Humidity out of valid range (0 to 100%)", None
                
                processed.append([temp, hum])
                
            except (ValueError, TypeError):
                return False, f"Reading {i+1}: Invalid numeric values", None
        
        return True, None, np.array(processed)
    
    def predict(self, historical_data):
        """
        Make prediction based on historical data
        
        Args:
            historical_data: List of 20 dictionaries with temperatura and humedad
            
        Returns:
            dict: Prediction results with temperatura_predicha and humedad_predicha
        """
        # Ensure model is loaded
        if self.model is None or self.scaler is None:
            if not self.load_model():
                raise ValueError("Failed to load LSTM model or scaler")
        
        # Validate input
        is_valid, error, processed_data = self.validate_input(historical_data)
        if not is_valid:
            raise ValueError(error)
        
        print(f"[LSTMPredictor] Processing {len(historical_data)} historical readings")
        
        # Normalize using the scaler
        normalized_data = self.scaler.transform(processed_data)
        
        # Reshape for LSTM: (1, window_size, num_features)
        X_input = normalized_data.reshape(1, self.window_size, len(self.features))
        
        print(f"[LSTMPredictor] Input shape: {X_input.shape}")
        
        # Make prediction
        prediction_normalized = self.model.predict(X_input, verbose=0)
        
        # Denormalize prediction
        prediction_real = self.scaler.inverse_transform(prediction_normalized)[0]
        
        temp_pred, hum_pred = prediction_real
        
        print(f"[LSTMPredictor] Prediction: Temp={temp_pred:.2f}°C, Humidity={hum_pred:.2f}%")
        
        # Calculate confidence based on historical variance
        historical_temps = [r[0] for r in processed_data]
        historical_hums = [r[1] for r in processed_data]
        
        temp_std = np.std(historical_temps)
        hum_std = np.std(historical_hums)
        
        # Simple confidence metric (lower variance = higher confidence)
        temp_confidence = max(0.5, min(1.0, 1.0 - (temp_std / 10)))
        hum_confidence = max(0.5, min(1.0, 1.0 - (hum_std / 20)))
        
        return {
            "temperatura_predicha": float(temp_pred),
            "humedad_predicha": float(hum_pred),
            "confianza_temperatura": float(temp_confidence),
            "confianza_humedad": float(hum_confidence),
            "dias_adelante": self.model_config["forecast_horizon"],
            "ventana_utilizada": self.window_size,
            "estadisticas_historicas": {
                "temperatura_promedio": float(np.mean(historical_temps)),
                "temperatura_min": float(np.min(historical_temps)),
                "temperatura_max": float(np.max(historical_temps)),
                "humedad_promedio": float(np.mean(historical_hums)),
                "humedad_min": float(np.min(historical_hums)),
                "humedad_max": float(np.max(historical_hums))
            }
        }
    
    def is_loaded(self):
        """Check if model and scaler are loaded"""
        return self.model is not None and self.scaler is not None
