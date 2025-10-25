"""
Pledge forms for task management and coffee chats.

This module contains form classes for pledge functionality including
task status updates and coffee chat logging.
"""

from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, DateField, SelectField, SubmitField
from wtforms.validators import DataRequired, Length, Optional
from datetime import date


class TaskStatusForm(FlaskForm):
    """
    Form for updating task status.
    
    Allows pledges to update their task status (todo, in_progress, done).
    """
    status = SelectField('Status', 
                        choices=[('todo', 'To Do'), 
                                ('in_progress', 'In Progress'), 
                                ('done', 'Completed')],
                        validators=[DataRequired()])
    submit = SubmitField('Update Status')


class CoffeeChatForm(FlaskForm):
    """
    Form for logging coffee chats.
    
    Allows pledges to log coffee meetings with other members.
    """
    partner_name = StringField('Partner Name', 
                              validators=[DataRequired(), Length(min=1, max=100)])
    date = DateField('Date', 
                     validators=[DataRequired()], 
                     default=date.today)
    notes = TextAreaField('Notes', 
                         validators=[Optional(), Length(max=500)])
    submit = SubmitField('Log Coffee Chat')
