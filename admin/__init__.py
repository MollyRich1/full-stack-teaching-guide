"""
Admin blueprint package.

This package handles admin-only functionality including task management,
user assignment, and administrative dashboards. All routes require admin role.
"""

from flask import Blueprint

admin_bp = Blueprint('admin', __name__)

# Import routes to register them with the blueprint
from . import routes
