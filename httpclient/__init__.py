"""
HttpClient - A Simple HTTP Request Library

Provides utilities for making HTTP requests with retry support.
"""

__version__ = "0.1.0"

from .core import (
    HttpClient,
    Response,
    get,
    post
)

__all__ = [
    'HttpClient',
    'Response',
    'get',
    'post'
]

