"""
Storage package initialization.
Contains database for the application authentication.
"""
from .auth_db import AuthenticationDB

__all__ = [
    'AuthenticationDB'
]
