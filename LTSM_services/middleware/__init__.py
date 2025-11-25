"""
Middleware module for authentication and CORS
"""
from .auth import require_api_key
from .cors import setup_cors

__all__ = ['require_api_key', 'setup_cors']
