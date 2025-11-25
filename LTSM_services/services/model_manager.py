"""
Model Manager - Centralized ML model loading and prediction
"""
import os
import tensorflow as tf
import numpy as np
from config.settings import Config

class ModelManager:
    """
    Singleton class to manage multiple ML models
    """
    _instance = None
    _models = {}
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(ModelManager, cls).__new__(cls)
        return cls._instance
    
    def __init__(self):
        """Initialize model manager"""
        if not hasattr(self, 'initialized'):
            self.initialized = True
            print("[ModelManager] Initialized")
    
    def load_model(self, model_name):
        """
        Load a specific model into memory
        
        Args:
            model_name: Name of the model to load (from Config.MODELS)
            
        Returns:
            bool: True if loaded successfully, False otherwise
        """
        if model_name not in Config.MODELS:
            print(f"[ModelManager] Error: Unknown model '{model_name}'")
            return False
        
        if model_name in self._models:
            print(f"[ModelManager] Model '{model_name}' already loaded")
            return True
        
        model_config = Config.MODELS[model_name]
        model_path = model_config["path"]
        
        try:
            print(f"[ModelManager] Loading model '{model_name}' from {model_path}")
            
            if not os.path.exists(model_path):
                print(f"[ModelManager] Error: Model file not found at {model_path}")
                return False
            
            model = tf.keras.models.load_model(model_path)
            self._models[model_name] = model
            
            print(f"[ModelManager] ✓ Model '{model_name}' loaded successfully")
            return True
            
        except Exception as e:
            print(f"[ModelManager] Error loading model '{model_name}': {str(e)}")
            import traceback
            traceback.print_exc()
            return False
    
    def get_model(self, model_name):
        """
        Get a model, loading it if necessary
        
        Args:
            model_name: Name of the model
            
        Returns:
            Model object or None if failed to load
        """
        if model_name not in self._models:
            if not self.load_model(model_name):
                return None
        
        return self._models.get(model_name)
    
    def predict(self, model_name, image_array):
        """
        Run prediction on an image
        
        Args:
            model_name: Name of the model to use
            image_array: Preprocessed numpy array
            
        Returns:
            dict: Prediction results with label, confidence, and all predictions
        """
        model = self.get_model(model_name)
        
        if model is None:
            raise ValueError(f"Model '{model_name}' could not be loaded")
        
        model_config = Config.MODELS[model_name]
        class_names = model_config["classes"]
        
        # Run prediction
        print(f"[ModelManager] Running prediction with '{model_name}'")
        prediction = model.predict(image_array, verbose=0)
        
        predicted_index = int(np.argmax(prediction[0]))
        confidence = float(np.max(prediction[0]))
        
        # Handle case where classes are not defined
        if class_names:
            predicted_label = class_names[predicted_index]
            all_predictions = {
                class_names[i]: float(prediction[0][i])
                for i in range(len(class_names))
            }
        else:
            predicted_label = f"class_{predicted_index}"
            all_predictions = {
                f"class_{i}": float(prediction[0][i])
                for i in range(len(prediction[0]))
            }
        
        print(f"[ModelManager] Prediction: {predicted_label} ({confidence:.2%})")
        
        return {
            "model": model_name,
            "predicted_class": predicted_label,
            "confidence": confidence,
            "all_predictions": all_predictions
        }
    
    def list_models(self):
        """
        List all available models
        
        Returns:
            dict: Information about all configured models
        """
        models_info = {}
        
        for model_name, model_config in Config.MODELS.items():
            models_info[model_name] = {
                "description": model_config["description"],
                "loaded": model_name in self._models,
                "path": model_config["path"],
                "exists": os.path.exists(model_config["path"]),
                "input_size": model_config["input_size"],
                "num_classes": len(model_config["classes"]) if model_config["classes"] else "unknown"
            }
        
        return models_info
    
    def is_loaded(self, model_name):
        """Check if a model is loaded"""
        return model_name in self._models
    
    def unload_model(self, model_name):
        """Unload a model from memory"""
        if model_name in self._models:
            del self._models[model_name]
            print(f"[ModelManager] Model '{model_name}' unloaded")
            return True
        return False
