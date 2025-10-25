"""
UserTask model for tracking task assignments and status.

This model represents the many-to-many relationship between users and tasks,
tracking the status of each assignment (todo, in_progress, done).
"""

from datetime import datetime
from app import db


class UserTask(db.Model):
    """
    UserTask model for task assignments.
    
    Represents the assignment of a task to a user with status tracking.
    Each user can have multiple task assignments, and each task can be
    assigned to multiple users.
    """
    
    __tablename__ = 'user_tasks'
    
    # Primary key
    id = db.Column(db.Integer, primary_key=True)
    
    # Foreign keys
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    task_id = db.Column(db.Integer, db.ForeignKey('tasks.id'), nullable=False)
    
    # Status tracking
    status = db.Column(db.Enum('todo', 'in_progress', 'done', name='task_status'), 
                      default='todo', nullable=False)
    
    # Optional due date
    due_date = db.Column(db.Date, nullable=True)
    
    # Timestamps
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)
    
    # Unique constraint to prevent duplicate assignments
    __table_args__ = (db.UniqueConstraint('user_id', 'task_id', name='unique_user_task'),)
    
    def update_status(self, new_status):
        """
        Update task status and timestamp.
        
        Args:
            new_status (str): New status ('todo', 'in_progress', 'done')
        """
        self.status = new_status
        self.updated_at = datetime.utcnow()
        db.session.commit()
    
    def is_completed(self):
        """
        Check if task is completed.
        
        Returns:
            bool: True if status is 'done', False otherwise
        """
        return self.status == 'done'
    
    def is_in_progress(self):
        """
        Check if task is in progress.
        
        Returns:
            bool: True if status is 'in_progress', False otherwise
        """
        return self.status == 'in_progress'
    
    def get_status_display(self):
        """
        Get human-readable status display.
        
        Returns:
            str: Formatted status string
        """
        status_map = {
            'todo': 'To Do',
            'in_progress': 'In Progress',
            'done': 'Completed'
        }
        return status_map.get(self.status, self.status)
    
    def __repr__(self):
        """String representation of UserTask object."""
        return f'<UserTask user_id={self.user_id} task_id={self.task_id} status={self.status}>'
