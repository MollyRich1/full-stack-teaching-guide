"""
User service for business logic operations.

This module contains business logic for user-related operations
including user management, role checking, and user statistics.
"""

from app import db
from models.user import User
from models.user_task import UserTask


class UserService:
    """
    Service class for user-related business logic.
    
    Handles complex operations involving users, roles, and user management.
    """
    
    @staticmethod
    def create_user(name, email, password, role='pledge'):
        """
        Create a new user with hashed password.
        
        Args:
            name (str): User's full name
            email (str): User's email address
            password (str): Plain text password
            role (str): User role ('admin' or 'pledge')
            
        Returns:
            User: Created user object
        """
        user = User(name=name, email=email, role=role)
        user.set_password(password)
        
        db.session.add(user)
        db.session.commit()
        
        return user
    
    @staticmethod
    def get_user_by_email(email):
        """
        Get user by email address.
        
        Args:
            email (str): Email address to search for
            
        Returns:
            User or None: User object if found, None otherwise
        """
        return User.query.filter_by(email=email).first()
    
    @staticmethod
    def get_all_pledges():
        """
        Get all users with pledge role.
        
        Returns:
            list: List of User objects with pledge role
        """
        return User.query.filter_by(role='pledge').all()
    
    @staticmethod
    def get_all_admins():
        """
        Get all users with admin role.
        
        Returns:
            list: List of User objects with admin role
        """
        return User.query.filter_by(role='admin').all()
    
    @staticmethod
    def get_user_task_summary(user_id):
        """
        Get comprehensive task summary for a user.
        
        Args:
            user_id (int): ID of user to get summary for
            
        Returns:
            dict: Dictionary with user task summary
        """
        user = User.query.get(user_id)
        if not user:
            return None
        
        user_tasks = UserTask.query.filter_by(user_id=user_id).all()
        
        # Calculate statistics
        total_tasks = len(user_tasks)
        completed_tasks = len([ut for ut in user_tasks if ut.status == 'done'])
        in_progress_tasks = len([ut for ut in user_tasks if ut.status == 'in_progress'])
        todo_tasks = len([ut for ut in user_tasks if ut.status == 'todo'])
        
        # Calculate completion rate
        completion_rate = (completed_tasks / total_tasks * 100) if total_tasks > 0 else 0
        
        # Get recent activity
        recent_tasks = user_tasks[-5:] if user_tasks else []
        
        return {
            'user': user,
            'total_tasks': total_tasks,
            'completed_tasks': completed_tasks,
            'in_progress_tasks': in_progress_tasks,
            'todo_tasks': todo_tasks,
            'completion_rate': round(completion_rate, 1),
            'recent_tasks': recent_tasks
        }
    
    @staticmethod
    def get_admin_dashboard_stats():
        """
        Get statistics for admin dashboard.
        
        Returns:
            dict: Dictionary with admin dashboard statistics
        """
        total_users = User.query.count()
        total_pledges = User.query.filter_by(role='pledge').count()
        total_admins = User.query.filter_by(role='admin').count()
        total_assignments = UserTask.query.count()
        
        # Get recent activity
        recent_users = User.query.order_by(User.created_at.desc()).limit(5).all()
        recent_assignments = UserTask.query.order_by(UserTask.updated_at.desc()).limit(5).all()
        
        return {
            'total_users': total_users,
            'total_pledges': total_pledges,
            'total_admins': total_admins,
            'total_assignments': total_assignments,
            'recent_users': recent_users,
            'recent_assignments': recent_assignments
        }
