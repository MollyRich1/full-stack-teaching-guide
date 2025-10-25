"""
Configuration classes for different environments.

This module defines configuration classes for development and production
environments, handling database URLs, secret keys, and other environment-specific settings.
"""

import os
from urllib.parse import urlparse


class Config:
    """Base configuration class with common settings."""
    
    # Security
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-change-in-production'
    
    # Database
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # Admin user defaults
    ADMIN_EMAIL = os.environ.get('ADMIN_EMAIL') or 'admin@pledgetracker.com'
    ADMIN_PASSWORD = os.environ.get('ADMIN_PASSWORD') or 'admin123'


class DevelopmentConfig(Config):
    """Development configuration with SQLite database."""
    
    DEBUG = True
    # SQLite database in instance folder
    SQLALCHEMY_DATABASE_URI = 'sqlite:///pledge_tracker.db'


class ProductionConfig(Config):
    """Production configuration with PostgreSQL database."""
    
    DEBUG = False
    
    # Parse DATABASE_URL for PostgreSQL
    database_url = os.environ.get('DATABASE_URL')
    if database_url:
        # Handle both postgres:// and postgresql:// URLs
        if database_url.startswith('postgres://'):
            database_url = database_url.replace('postgres://', 'postgresql://', 1)
        SQLALCHEMY_DATABASE_URI = database_url
    else:
        # Fallback to environment variables
        db_host = os.environ.get('DB_HOST', 'localhost')
        db_port = os.environ.get('DB_PORT', '5432')
        db_name = os.environ.get('DB_NAME', 'pledge_tracker')
        db_user = os.environ.get('DB_USER', 'postgres')
        db_password = os.environ.get('DB_PASSWORD', '')
        
        SQLALCHEMY_DATABASE_URI = f'postgresql://{db_user}:{db_password}@{db_host}:{db_port}/{db_name}'
