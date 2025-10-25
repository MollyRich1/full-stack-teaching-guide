"""
Authentication blueprint package.

This package handles user authentication including login, registration,
and logout functionality. Uses Flask-Login for session management.
"""

from flask import Blueprint

auth_bp = Blueprint('auth', __name__)

# Import routes to register them with the blueprint
from . import routes
