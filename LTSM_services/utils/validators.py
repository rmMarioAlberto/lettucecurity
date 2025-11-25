"""
Input validation utilities
"""
from PIL import Image
from config.settings import Config

def validate_image_data(data):
    """
    Validate that request contains valid image data
    
    Args:
        data: Request JSON data
        
    Returns:
        tuple: (is_valid, error_message)
    """
    if not data:
        return False, "No JSON data received"
    
    if "image" not in data and "image_url" not in data:
        return False, "Must provide either 'image' (base64) or 'image_url'"
    
    return True, None

def validate_image_size(image):
    """
    Validate image size
    
    Args:
        image: PIL Image object
        
    Returns:
        tuple: (is_valid, error_message)
    """
    # Check dimensions
    width, height = image.size
    max_dimension = 4096
    
    if width > max_dimension or height > max_dimension:
        return False, f"Image dimensions too large. Max: {max_dimension}x{max_dimension}"
    
    return True, None

def validate_image_format(image):
    """
    Validate image format
    
    Args:
        image: PIL Image object
        
    Returns:
        tuple: (is_valid, error_message)
    """
    if image.format not in Config.ALLOWED_IMAGE_FORMATS and image.mode not in Config.ALLOWED_IMAGE_FORMATS:
        return False, f"Invalid image format. Allowed: {', '.join(Config.ALLOWED_IMAGE_FORMATS)}"
    
    return True, None
