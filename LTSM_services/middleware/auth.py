"""
Authentication middleware
"""
from functools import wraps
from flask import request, jsonify
from config.settings import Config

def require_api_key(f):
    """
    Decorator to require API key authentication
    
    Usage:
        @app.route('/protected')
        @require_api_key
        def protected_route():
            return {'message': 'Success'}
    """
    @wraps(f)
    def decorated_function(*args, **kwargs):
        # Get API key from header
        api_key = request.headers.get('X-API-Key')
        
        if not api_key:
            return jsonify({
                "error": "Authentication required",
                "message": "Missing X-API-Key header"
            }), 401
        
        # Validate API key
        if api_key not in Config.API_KEYS:
            return jsonify({
                "error": "Authentication failed",
                "message": "Invalid API key"
            }), 403
        
        # API key is valid, proceed
        return f(*args, **kwargs)
    
    return decorated_function

def get_api_key_from_request():
    """Extract API key from request headers"""
    return request.headers.get('X-API-Key')
