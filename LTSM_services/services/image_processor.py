"""
Image Processor - Handle image loading and preprocessing
"""
import base64
import io
import requests
import numpy as np
from PIL import Image
from utils.validators import validate_image_size, validate_image_format
from config.settings import Config

class ImageProcessor:
    """
    Handle image processing operations
    """
    
    @staticmethod
    def process_base64(image_str):
        """
        Process base64 encoded image
        
        Args:
            image_str: Base64 encoded image string
            
        Returns:
            PIL.Image: Processed image
        """
        try:
            # Remove data URL prefix if present
            if "," in image_str:
                image_str = image_str.split(",")[1]
            
            # Decode base64
            image_bytes = base64.b64decode(image_str)
            image = Image.open(io.BytesIO(image_bytes)).convert("RGB")
            
            return image
            
        except Exception as e:
            raise ValueError(f"Invalid base64 image data: {str(e)}")
    
    @staticmethod
    def process_url(image_url, timeout=10):
        """
        Download and process image from URL
        
        Args:
            image_url: URL of the image
            timeout: Request timeout in seconds
            
        Returns:
            PIL.Image: Processed image
        """
        try:
            response = requests.get(image_url, timeout=timeout)
            response.raise_for_status()
            
            image = Image.open(io.BytesIO(response.content)).convert("RGB")
            
            return image
            
        except requests.exceptions.RequestException as e:
            raise ValueError(f"Error downloading image: {str(e)}")
        except Exception as e:
            raise ValueError(f"Error processing image from URL: {str(e)}")
    
    @staticmethod
    def preprocess_for_model(image, model_name):
        """
        Preprocess image for a specific model
        
        Args:
            image: PIL Image object
            model_name: Name of the model (to get input size)
            
        Returns:
            numpy.ndarray: Preprocessed image array ready for prediction
        """
        # Validate image
        is_valid, error = validate_image_size(image)
        if not is_valid:
            raise ValueError(error)
        
        is_valid, error = validate_image_format(image)
        if not is_valid:
            raise ValueError(error)
        
        # Get target size for the model
        model_config = Config.MODELS.get(model_name)
        if not model_config:
            raise ValueError(f"Unknown model: {model_name}")
        
        target_size = model_config["input_size"]
        
        # Resize image
        image = image.resize(target_size)
        
        # Convert to array and normalize
        img_array = np.array(image, dtype=np.float32) / 255.0
        
        # Add batch dimension
        img_array = np.expand_dims(img_array, axis=0)
        
        return img_array
    
    @staticmethod
    def process_request_image(data, model_name):
        """
        Process image from request data (either base64 or URL)
        
        Args:
            data: Request JSON data
            model_name: Name of the model (for preprocessing)
            
        Returns:
            numpy.ndarray: Preprocessed image array
        """
        # Load image
        if "image_url" in data:
            print(f"[ImageProcessor] Processing image from URL")
            image = ImageProcessor.process_url(data["image_url"])
        elif "image" in data:
            print(f"[ImageProcessor] Processing base64 image")
            image = ImageProcessor.process_base64(data["image"])
        else:
            raise ValueError("No image data provided")
        
        # Preprocess for model
        print(f"[ImageProcessor] Preprocessing for model '{model_name}'")
        img_array = ImageProcessor.preprocess_for_model(image, model_name)
        
        return img_array
