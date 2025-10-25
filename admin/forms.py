"""
Admin forms for task management and assignment.

This module contains form classes for admin functionality including
task creation/editing and task assignment to users.
"""

from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, BooleanField, SubmitField, SelectMultipleField, SelectField
from wtforms.validators import DataRequired, Length
from models.user import User
from models.task import Task


class TaskForm(FlaskForm):
    """
    Form for creating and editing tasks.
    
    Used by admins to create task templates that can be assigned to pledges.
    """
    title = StringField('Task Title', validators=[DataRequired(), Length(min=1, max=200)])
    description = TextAreaField('Description', validators=[Length(max=1000)])
    is_required = BooleanField('Required Task')
    submit = SubmitField('Save Task')


class AssignTaskForm(FlaskForm):
    """
    Form for assigning tasks to users.
    
    Allows admins to select multiple users and assign them to specific tasks.
    """
    task = SelectField('Task', coerce=int, validators=[DataRequired()])
    users = SelectMultipleField('Users', coerce=int, validators=[DataRequired()])
    submit = SubmitField('Assign Tasks')
    
    def __init__(self, *args, **kwargs):
        super(AssignTaskForm, self).__init__(*args, **kwargs)
        
        # Populate task choices
        self.task.choices = [(t.id, t.title) for t in Task.query.all()]
        
        # Populate user choices (only pledges)
        self.users.choices = [(u.id, f"{u.name} ({u.email})") 
                             for u in User.query.filter_by(role='pledge').all()]
