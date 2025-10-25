"""
User model for authentication and authorization.

This model represents users in the system with support for both admin and pledge roles.
Includes password hashing using Werkzeug's security utilities.
"""

from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import UserMixin
from app import db


class User(UserMixin, db.Model):
    """
    User model for authentication and role-based access control.
    
    Supports two roles: 'admin' (can manage tasks and assignments) and 
    'pledge' (can view assigned tasks and update status).
    """
    
    __tablename__ = 'users'
    
    # Primary key
    id = db.Column(db.Integer, primary_key=True)
    
    # User information
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(255), nullable=False)
    
    # Role-based access control
    role = db.Column(db.Enum('admin', 'pledge', name='user_roles'), nullable=False, default='pledge')
    
    # Timestamps
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    
    # Relationships
    created_tasks = db.relationship('Task', backref='creator', lazy='dynamic')
    assigned_tasks = db.relationship('UserTask', backref='user', lazy='dynamic')
    coffee_chats = db.relationship('CoffeeChat', backref='pledge', lazy='dynamic')
    
    def set_password(self, password):
        """
        Hash and set user password.
        
        Args:
            password (str): Plain text password to hash
        """
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        """
        Verify user password.
        
        Args:
            password (str): Plain text password to verify
            
        Returns:
            bool: True if password matches, False otherwise
        """
        return check_password_hash(self.password_hash, password)
    
    def is_admin(self):
        """
        Check if user has admin privileges.
        
        Returns:
            bool: True if user is admin, False otherwise
        """
        return self.role == 'admin'
    
    def is_pledge(self):
        """
        Check if user has pledge privileges.
        
        Returns:
            bool: True if user is pledge, False otherwise
        """
        return self.role == 'pledge'
    
    def __repr__(self):
        """String representation of User object."""
        return f'<User {self.email}>'
