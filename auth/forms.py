"""
Authentication forms using Flask-WTF.

This module contains form classes for user registration and login.
Demonstrates both Flask-WTF form handling and basic validation.
"""

from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField, SelectField
from wtforms.validators import DataRequired, Email, Length, EqualTo, ValidationError
from models.user import User


class LoginForm(FlaskForm):
    """
    Login form with email and password fields.
    
    Uses Flask-WTF for CSRF protection and form validation.
    """
    email = StringField('Email', validators=[DataRequired(), Email()])
    password = PasswordField('Password', validators=[DataRequired()])
    submit = SubmitField('Login')


class RegisterForm(FlaskForm):
    """
    Registration form for new users.
    
    Includes validation for email uniqueness and password confirmation.
    """
    name = StringField('Full Name', validators=[DataRequired(), Length(min=2, max=100)])
    email = StringField('Email', validators=[DataRequired(), Email()])
    password = PasswordField('Password', validators=[
        DataRequired(), 
        Length(min=6, message='Password must be at least 6 characters long')
    ])
    password2 = PasswordField('Confirm Password', validators=[
        DataRequired(), 
        EqualTo('password', message='Passwords must match')
    ])
    role = SelectField('Role', choices=[('pledge', 'Pledge'), ('admin', 'Admin')], 
                      default='pledge')
    submit = SubmitField('Register')
    
    def validate_email(self, email):
        """
        Validate that email is unique.
        
        Args:
            email: Email field to validate
            
        Raises:
            ValidationError: If email already exists
        """
        user = User.query.filter_by(email=email.data).first()
        if user:
            raise ValidationError('Email already registered. Please use a different email.')
