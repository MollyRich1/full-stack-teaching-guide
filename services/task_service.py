"""
Task service for business logic operations.

This module contains business logic for task-related operations
including assignment, status updates, and task management.
"""

from app import db
from models.task import Task
from models.user_task import UserTask
from models.user import User


class TaskService:
    """
    Service class for task-related business logic.
    
    Handles complex operations involving tasks, assignments, and status updates.
    """
    
    @staticmethod
    def assign_task_to_user(task_id, user_id):
        """
        Assign a task to a user.
        
        Args:
            task_id (int): ID of task to assign
            user_id (int): ID of user to assign task to
            
        Returns:
            bool: True if assignment successful, False if already assigned
        """
        # Check if assignment already exists
        existing = UserTask.query.filter_by(user_id=user_id, task_id=task_id).first()
        if existing:
            return False
        
        # Create new assignment
        user_task = UserTask(user_id=user_id, task_id=task_id)
        db.session.add(user_task)
        db.session.commit()
        
        return True
    
    @staticmethod
    def assign_task_to_multiple_users(task_id, user_ids):
        """
        Assign a task to multiple users.
        
        Args:
            task_id (int): ID of task to assign
            user_ids (list): List of user IDs to assign task to
            
        Returns:
            int: Number of successful assignments
        """
        successful_assignments = 0
        
        for user_id in user_ids:
            if TaskService.assign_task_to_user(task_id, user_id):
                successful_assignments += 1
        
        return successful_assignments
    
    @staticmethod
    def update_task_status(user_task_id, new_status):
        """
        Update the status of a user task assignment.
        
        Args:
            user_task_id (int): ID of UserTask to update
            new_status (str): New status ('todo', 'in_progress', 'done')
            
        Returns:
            bool: True if update successful, False otherwise
        """
        user_task = UserTask.query.get(user_task_id)
        if not user_task:
            return False
        
        if new_status in ['todo', 'in_progress', 'done']:
            user_task.update_status(new_status)
            return True
        
        return False
    
    @staticmethod
    def get_user_task_stats(user_id):
        """
        Get task statistics for a user.
        
        Args:
            user_id (int): ID of user to get stats for
            
        Returns:
            dict: Dictionary with task statistics
        """
        user_tasks = UserTask.query.filter_by(user_id=user_id).all()
        
        total_tasks = len(user_tasks)
        completed_tasks = len([ut for ut in user_tasks if ut.status == 'done'])
        in_progress_tasks = len([ut for ut in user_tasks if ut.status == 'in_progress'])
        todo_tasks = len([ut for ut in user_tasks if ut.status == 'todo'])
        
        completion_rate = (completed_tasks / total_tasks * 100) if total_tasks > 0 else 0
        
        return {
            'total_tasks': total_tasks,
            'completed_tasks': completed_tasks,
            'in_progress_tasks': in_progress_tasks,
            'todo_tasks': todo_tasks,
            'completion_rate': round(completion_rate, 1)
        }
    
    @staticmethod
    def get_task_completion_stats(task_id):
        """
        Get completion statistics for a task.
        
        Args:
            task_id (int): ID of task to get stats for
            
        Returns:
            dict: Dictionary with completion statistics
        """
        user_tasks = UserTask.query.filter_by(task_id=task_id).all()
        
        total_assignments = len(user_tasks)
        completed_assignments = len([ut for ut in user_tasks if ut.status == 'done'])
        in_progress_assignments = len([ut for ut in user_tasks if ut.status == 'in_progress'])
        todo_assignments = len([ut for ut in user_tasks if ut.status == 'todo'])
        
        completion_rate = (completed_assignments / total_assignments * 100) if total_assignments > 0 else 0
        
        return {
            'total_assignments': total_assignments,
            'completed_assignments': completed_assignments,
            'in_progress_assignments': in_progress_assignments,
            'todo_assignments': todo_assignments,
            'completion_rate': round(completion_rate, 1)
        }
