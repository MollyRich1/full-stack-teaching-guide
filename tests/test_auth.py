"""
Authentication tests.

These tests verify user registration, login, logout, and authentication
functionality including password hashing and session management.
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
    app.config['WTF_CSRF_ENABLED'] = False  # Disable CSRF for testing
    
    with app.app_context():
        db.create_all()
        yield app
        db.drop_all()


@pytest.fixture
def client(app):
    """Create test client."""
    return app.test_client()


@pytest.fixture
def sample_user(app):
    """Create a sample user for testing."""
    with app.app_context():
        user = User(name='Test User', email='test@example.com', role='pledge')
        user.set_password('test123')
        db.session.add(user)
        db.session.commit()
        return user


def test_user_registration(client):
    """Test user registration process."""
    response = client.post('/auth/register', data={
        'name': 'New User',
        'email': 'newuser@example.com',
        'password': 'password123',
        'password2': 'password123',
        'role': 'pledge'
    })
    
    # Should redirect after successful registration
    assert response.status_code == 302
    
    # Verify user was created in database
    with client.application.app_context():
        user = User.query.filter_by(email='newuser@example.com').first()
        assert user is not None
        assert user.name == 'New User'
        assert user.role == 'pledge'


def test_user_login(client, sample_user):
    """Test user login process."""
    response = client.post('/auth/login', data={
        'email': 'test@example.com',
        'password': 'test123'
    })
    
    # Should redirect after successful login
    assert response.status_code == 302


def test_invalid_login(client, sample_user):
    """Test login with invalid credentials."""
    response = client.post('/auth/login', data={
        'email': 'test@example.com',
        'password': 'wrongpassword'
    })
    
    # Should stay on login page with error
    assert response.status_code == 200
    assert b'Invalid email or password' in response.data


def test_logout(client, sample_user):
    """Test user logout process."""
    # First login
    client.post('/auth/login', data={
        'email': 'test@example.com',
        'password': 'test123'
    })
    
    # Then logout
    response = client.get('/auth/logout')
    assert response.status_code == 302


def test_password_hashing(sample_user):
    """Test that passwords are properly hashed."""
    assert sample_user.password_hash != 'test123'  # Should be hashed
    assert sample_user.check_password('test123')  # Should verify correctly
    assert not sample_user.check_password('wrongpassword')  # Should fail


def test_user_roles(sample_user):
    """Test user role functionality."""
    assert sample_user.is_pledge()
    assert not sample_user.is_admin()
    
    # Test admin user
    admin = User(name='Admin', email='admin@example.com', role='admin')
    assert admin.is_admin()
    assert not admin.is_pledge()


def test_duplicate_email_registration(client, sample_user):
    """Test that duplicate email registration fails."""
    response = client.post('/auth/register', data={
        'name': 'Another User',
        'email': 'test@example.com',  # Same email as existing user
        'password': 'password123',
        'password2': 'password123',
        'role': 'pledge'
    })
    
    # Should stay on register page with error
    assert response.status_code == 200
    assert b'Email already registered' in response.data
