"""
Flask application factory for Pledge Tracker Mini.

This module creates and configures the Flask application with all necessary
extensions, blueprints, and error handlers. The app follows a factory pattern
to allow for easy testing and configuration management.
"""

from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_migrate import Migrate
from flask_wtf.csrf import CSRFProtect
import os

# Initialize extensions (but don't configure them yet)
db = SQLAlchemy()
login_manager = LoginManager()
migrate = Migrate()
csrf = CSRFProtect()


def create_app(config_name=None):
    """
    Application factory function.
    
    Creates and configures a Flask application instance with all necessary
    extensions, blueprints, and error handlers.
    
    Args:
        config_name: Configuration name ('development', 'production', etc.)
        
    Returns:
        Flask: Configured Flask application instance
    """
    app = Flask(__name__)
    
    # Load configuration
    if config_name is None:
        config_name = os.environ.get('FLASK_ENV', 'development')
    
    if config_name == 'production':
        app.config.from_object('config.ProductionConfig')
    else:
        app.config.from_object('config.DevelopmentConfig')
    
    # Initialize extensions with app
    db.init_app(app)
    login_manager.init_app(app)
    migrate.init_app(app, db)
    csrf.init_app(app)
    
    # Configure login manager
    login_manager.login_view = 'auth.login'
    login_manager.login_message = 'Please log in to access this page.'
    login_manager.login_message_category = 'info'
    
    # Import models to ensure they're registered with SQLAlchemy
    from models.user import User
    
    @login_manager.user_loader
    def load_user(user_id):
        """Load user by ID for Flask-Login session management."""
        return User.query.get(int(user_id))
    
    # Register blueprints
    from auth import auth_bp
    from admin import admin_bp
    from pledge import pledge_bp
    
    app.register_blueprint(auth_bp, url_prefix='/auth')
    app.register_blueprint(admin_bp, url_prefix='/admin')
    app.register_blueprint(pledge_bp, url_prefix='/pledge')
    
    # Register error handlers
    @app.errorhandler(403)
    def forbidden(error):
        """Handle 403 Forbidden errors with custom page."""
        from flask import render_template
        return render_template('errors/403.html'), 403
    
    @app.errorhandler(404)
    def not_found(error):
        """Handle 404 Not Found errors with custom page."""
        from flask import render_template
        return render_template('errors/404.html'), 404
    
    # Root route - redirect based on user role
    @app.route('/')
    def index():
        """Root route that redirects users to appropriate dashboard."""
        from flask import redirect, url_for
        from flask_login import current_user
        
        if not current_user.is_authenticated:
            return redirect(url_for('auth.login'))
        elif current_user.role == 'admin':
            return redirect(url_for('admin.dashboard'))
        else:
            return redirect(url_for('pledge.dashboard'))
    
    return app
