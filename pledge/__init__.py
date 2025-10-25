"""
Pledge blueprint package.

This package handles pledge-facing functionality including task dashboard,
status updates, and coffee chat logging. All routes require authentication.
"""

from flask import Blueprint

pledge_bp = Blueprint('pledge', __name__)

# Import routes to register them with the blueprint
from . import routes
