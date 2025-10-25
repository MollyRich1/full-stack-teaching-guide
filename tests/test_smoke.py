"""
Smoke tests for basic application functionality.

These tests verify that the application starts correctly and basic
routes are accessible without errors.
"""

import pytest
from app import create_app, db
from models.user import User


@pytest.fixture
def app():
    """Create application for testing."""
    app = create_app('testing')
    app.config['TESTING'] = True
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
    
    with app.app_context():
        db.create_all()
        yield app
        db.drop_all()


@pytest.fixture
def client(app):
    """Create test client."""
    return app.test_client()


def test_app_creation(app):
    """Test that the application can be created."""
    assert app is not None
    assert app.config['TESTING'] is True


def test_home_redirect(client):
    """Test that home route redirects to login when not authenticated."""
    response = client.get('/')
    assert response.status_code == 302  # Redirect to login


def test_login_page_loads(client):
    """Test that login page loads without errors."""
    response = client.get('/auth/login')
    assert response.status_code == 200
    assert b'Login' in response.data


def test_register_page_loads(client):
    """Test that register page loads without errors."""
    response = client.get('/auth/register')
    assert response.status_code == 200
    assert b'Register' in response.data


def test_database_connection(app):
    """Test that database connection works."""
    with app.app_context():
        # Try to create a simple user
        user = User(name='Test User', email='test@example.com', role='pledge')
        user.set_password('test123')
        db.session.add(user)
        db.session.commit()
        
        # Verify user was created
        found_user = User.query.filter_by(email='test@example.com').first()
        assert found_user is not None
        assert found_user.name == 'Test User'
