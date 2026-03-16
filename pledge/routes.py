"""
Pledge routes for task management and coffee chat logging.

This module handles pledge-facing functionality including task dashboard,
status updates, and coffee chat management. All routes require authentication.
"""

from flask import render_template, redirect, url_for, flash, request, jsonify
from flask_login import login_required, current_user
from app import db
from models.user_task import UserTask
from models.coffee_chat import CoffeeChat
from .forms import TaskStatusForm, CoffeeChatForm
from . import pledge_bp


@pledge_bp.route('/')
@login_required
def dashboard():
    """
    Pledge dashboard showing assigned tasks.
    
    Displays all tasks assigned to the current user with status and actions.
    """
    # Get user's assigned tasks
    user_tasks = UserTask.query.filter_by(user_id=current_user.id).all()
    
    # Separate tasks by status for better organization
    todo_tasks = [ut for ut in user_tasks if ut.status == 'todo']
    in_progress_tasks = [ut for ut in user_tasks if ut.status == 'in_progress']
    done_tasks = [ut for ut in user_tasks if ut.status == 'done']
    
    return render_template('pledge/dashboard.html',
                         todo_tasks=todo_tasks,
                         in_progress_tasks=in_progress_tasks,
                         done_tasks=done_tasks)


@pledge_bp.route('/tasks/<int:user_task_id>/update-status', methods=['POST'])
@login_required
def update_task_status(user_task_id):
    """
    Update task status for current user.
    
    Args:
        user_task_id: ID of UserTask to update
    """
    user_task = UserTask.query.get_or_404(user_task_id)
    
    # Verify ownership
    if user_task.user_id != current_user.id:
        flash('Access denied.', 'error')
        return redirect(url_for('pledge.dashboard'))
    
    # Get new status from form
    new_status = request.form.get('status')
    if new_status in ['todo', 'in_progress', 'done']:
        user_task.update_status(new_status)
        flash('Task status updated successfully!', 'success')
    else:
        flash('Invalid status.', 'error')
    
    return redirect(url_for('pledge.dashboard'))


@pledge_bp.route('/chats')
@login_required
def coffee_chats():
    """
    List all coffee chats for current user.
    
    Shows all coffee chats logged by the current pledge.
    """
    chats = CoffeeChat.query.filter_by(pledge_id=current_user.id)\
                           .order_by(CoffeeChat.date.desc()).all()
    return render_template('chats/list.html', chats=chats)


@pledge_bp.route('/chats/create', methods=['GET', 'POST'])
@login_required
def create_coffee_chat():
    """
    Create new coffee chat log.
    
    GET: Display coffee chat form
    POST: Process form and create new coffee chat
    """
    form = CoffeeChatForm()
    
    if form.validate_on_submit():
        # Create new coffee chat
        chat = CoffeeChat(
            pledge_id=current_user.id,
            partner_name=form.partner_name.data,
            date=form.date.data,
            notes=form.notes.data
        )
        
        db.session.add(chat)
        db.session.commit()
        
        flash('Coffee chat logged successfully!', 'success')
        return redirect(url_for('pledge.coffee_chats'))
    
    return render_template('chats/form.html', form=form, title='Log Coffee Chat')


@pledge_bp.route('/chats/<int:chat_id>/edit', methods=['GET', 'POST'])
@login_required
def edit_coffee_chat(chat_id):
    """
    Edit existing coffee chat.
    
    Args:
        chat_id: ID of coffee chat to edit
    """
    chat = CoffeeChat.query.get_or_404(chat_id)
    
    # Verify ownership
    if chat.pledge_id != current_user.id:
        flash('Access denied.', 'error')
        return redirect(url_for('pledge.coffee_chats'))
    
    form = CoffeeChatForm(obj=chat)
    
    if form.validate_on_submit():
        # Update coffee chat
        chat.partner_name = form.partner_name.data
        chat.date = form.date.data
        chat.notes = form.notes.data
        
        db.session.commit()
        
        flash('Coffee chat updated successfully!', 'success')
        return redirect(url_for('pledge.coffee_chats'))
    
    return render_template('chats/form.html', form=form, title='Edit Coffee Chat', chat=chat)


@pledge_bp.route('/chats/<int:chat_id>/delete', methods=['POST'])
@login_required
def delete_coffee_chat(chat_id):
    """
    Delete coffee chat.
    
    Args:
        chat_id: ID of coffee chat to delete
    """
    chat = CoffeeChat.query.get_or_404(chat_id)
    
    # Verify ownership
    if chat.pledge_id != current_user.id:
        flash('Access denied.', 'error')
        return redirect(url_for('pledge.coffee_chats'))
    
    # Delete coffee chat
    db.session.delete(chat)
    db.session.commit()
    
    flash('Coffee chat deleted successfully!', 'success')
    return redirect(url_for('pledge.coffee_chats'))


@pledge_bp.route('/learn')
@login_required
def learn():
    """
    Interactive Web Dev Essentials tutorial page for pledges.

    Provides tutorial sections on HTML/CSS/JS and four interactive
    coding challenges backed by Ace Editor + sandboxed iframes.
    """
    return render_template('pledge/learn.html')


@pledge_bp.route('/architecture')
@login_required
def architecture():
    """
    Show application architecture documentation for pledges.
    
    Displays user-friendly information about how the application works
    and what students can learn from it.
    """
    return render_template('pledge/architecture.html')
