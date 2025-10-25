"""
Task model for managing task templates.

This model represents task templates that can be created by admins and
assigned to pledges. Tasks have a title, description, and required flag.
"""

from datetime import datetime
from app import db


class Task(db.Model):
    """
    Task model for task templates.
    
    Represents reusable task templates that can be assigned to multiple pledges.
    Tasks are created by admins and can be marked as required or optional.
    """
    
    __tablename__ = 'tasks'
    
    # Primary key
    id = db.Column(db.Integer, primary_key=True)
    
    # Task information
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, nullable=True)
    is_required = db.Column(db.Boolean, default=False, nullable=False)
    
    # Foreign keys
    created_by = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    
    # Timestamps
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    
    # Relationships
    user_assignments = db.relationship('UserTask', backref='task', lazy='dynamic', cascade='all, delete-orphan')
    
    def get_assigned_users(self):
        """
        Get list of users assigned to this task.
        
        Returns:
            list: List of User objects assigned to this task
        """
        return [user_task.user for user_task in self.user_assignments]
    
    def is_assigned_to_user(self, user_id):
        """
        Check if task is assigned to specific user.
        
        Args:
            user_id (int): ID of user to check
            
        Returns:
            bool: True if task is assigned to user, False otherwise
        """
        return self.user_assignments.filter_by(user_id=user_id).first() is not None
    
    def __repr__(self):
        """String representation of Task object."""
        return f'<Task {self.title}>'
