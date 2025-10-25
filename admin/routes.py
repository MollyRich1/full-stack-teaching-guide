"""
Admin routes for task management and user assignment.

This module handles admin-only functionality including task CRUD operations,
task assignment, and administrative dashboards. All routes require admin role.
"""

from flask import render_template, redirect, url_for, flash, request, jsonify
from flask_login import login_required, current_user
from app import db
from models.user import User
from models.task import Task
from models.user_task import UserTask
from .forms import TaskForm, AssignTaskForm
from . import admin_bp


def admin_required(f):
    """
    Decorator to require admin role for route access.
    
    Args:
        f: Function to decorate
        
    Returns:
        function: Decorated function with admin role check
    """
    from functools import wraps
    
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated or not current_user.is_admin():
            flash('Access denied. Admin privileges required.', 'error')
            return redirect(url_for('auth.login'))
        return f(*args, **kwargs)
    return decorated_function


@admin_bp.route('/')
@login_required
@admin_required
def dashboard():
    """
    Admin dashboard with overview statistics.
    
    Shows counts of users, tasks, and assignments for quick overview.
    """
    # Get statistics for dashboard
    total_users = User.query.count()
    total_pledges = User.query.filter_by(role='pledge').count()
    total_tasks = Task.query.count()
    total_assignments = UserTask.query.count()
    
    # Get recent activity
    recent_tasks = Task.query.order_by(Task.created_at.desc()).limit(5).all()
    recent_assignments = UserTask.query.order_by(UserTask.updated_at.desc()).limit(5).all()
    
    return render_template('admin/dashboard.html',
                         total_users=total_users,
                         total_pledges=total_pledges,
                         total_tasks=total_tasks,
                         total_assignments=total_assignments,
                         recent_tasks=recent_tasks,
                         recent_assignments=recent_assignments)


@admin_bp.route('/tasks')
@login_required
@admin_required
def tasks():
    """
    List all tasks with management options.
    
    Shows all task templates with options to edit, delete, or assign.
    """
    tasks = Task.query.order_by(Task.created_at.desc()).all()
    return render_template('admin/tasks.html', tasks=tasks)


@admin_bp.route('/tasks/create', methods=['GET', 'POST'])
@login_required
@admin_required
def create_task():
    """
    Create new task template.
    
    GET: Display task creation form
    POST: Process form and create new task
    """
    form = TaskForm()
    
    if form.validate_on_submit():
        # Create new task
        task = Task(
            title=form.title.data,
            description=form.description.data,
            is_required=form.is_required.data,
            created_by=current_user.id
        )
        
        db.session.add(task)
        db.session.commit()
        
        flash('Task created successfully!', 'success')
        return redirect(url_for('admin.tasks'))
    
    return render_template('admin/task_form.html', form=form, title='Create Task')


@admin_bp.route('/tasks/<int:task_id>/edit', methods=['GET', 'POST'])
@login_required
@admin_required
def edit_task(task_id):
    """
    Edit existing task template.
    
    Args:
        task_id: ID of task to edit
    """
    task = Task.query.get_or_404(task_id)
    form = TaskForm(obj=task)
    
    if form.validate_on_submit():
        # Update task
        task.title = form.title.data
        task.description = form.description.data
        task.is_required = form.is_required.data
        
        db.session.commit()
        
        flash('Task updated successfully!', 'success')
        return redirect(url_for('admin.tasks'))
    
    return render_template('admin/task_form.html', form=form, title='Edit Task', task=task)


@admin_bp.route('/tasks/<int:task_id>/delete', methods=['POST'])
@login_required
@admin_required
def delete_task(task_id):
    """
    Delete task template.
    
    Args:
        task_id: ID of task to delete
    """
    task = Task.query.get_or_404(task_id)
    
    # Delete task (cascade will handle user assignments)
    db.session.delete(task)
    db.session.commit()
    
    flash('Task deleted successfully!', 'success')
    return redirect(url_for('admin.tasks'))


@admin_bp.route('/assign', methods=['GET', 'POST'])
@login_required
@admin_required
def assign_tasks():
    """
    Assign tasks to users.
    
    GET: Display assignment form
    POST: Process assignment and create user task records
    """
    form = AssignTaskForm()
    
    if form.validate_on_submit():
        task = Task.query.get(form.task.data)
        user_ids = form.users.data
        
        # Create assignments
        assignments_created = 0
        for user_id in user_ids:
            # Check if assignment already exists
            existing = UserTask.query.filter_by(user_id=user_id, task_id=task.id).first()
            if not existing:
                user_task = UserTask(user_id=user_id, task_id=task.id)
                db.session.add(user_task)
                assignments_created += 1
        
        db.session.commit()
        
        flash(f'Successfully assigned task to {assignments_created} users!', 'success')
        return redirect(url_for('admin.assign_tasks'))
    
    return render_template('admin/assign.html', form=form)


@admin_bp.route('/users')
@login_required
@admin_required
def users():
    """
    List all users with their task assignments.
    
    Shows all users with their assigned tasks and completion status.
    """
    users = User.query.order_by(User.name).all()
    return render_template('admin/users.html', users=users)


@admin_bp.route('/architecture')
@login_required
@admin_required
def architecture():
    """
    Show application architecture documentation.
    
    Displays comprehensive information about how the application works,
    file structure, and development concepts for teaching purposes.
    """
    return render_template('admin/architecture.html')


@admin_bp.route('/architecture-test')
@login_required
@admin_required
def architecture_test():
    """
    Test route for architecture template.
    """
    return render_template('admin/architecture_test.html')


@admin_bp.route('/architecture-simple')
@login_required
@admin_required
def architecture_simple():
    """
    Simple architecture documentation.
    """
    return render_template('admin/architecture_simple.html')
