"""
Seed script for Pledge Tracker Mini.

This script creates the database tables and populates them with sample data
including an admin user, sample pledges, and task templates.
"""

import os
import sys
from datetime import datetime, date

# Add the parent directory to the path so we can import our app
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app import create_app, db
from models.user import User
from models.task import Task
from models.user_task import UserTask
from models.coffee_chat import CoffeeChat


def create_admin_user():
    """
    Create the initial admin user.
    
    Returns:
        User: Created admin user
    """
    # Get admin credentials from environment or use defaults
    admin_email = os.environ.get('ADMIN_EMAIL', 'admin@pledgetracker.com')
    admin_password = os.environ.get('ADMIN_PASSWORD', 'admin123')
    
    # Check if admin already exists
    admin = User.query.filter_by(email=admin_email).first()
    if admin:
        print(f"Admin user already exists: {admin_email}")
        return admin
    
    # Create admin user
    admin = User(
        name='System Administrator',
        email=admin_email,
        role='admin'
    )
    admin.set_password(admin_password)
    
    db.session.add(admin)
    db.session.commit()
    
    print(f"Created admin user: {admin_email}")
    return admin


def create_sample_pledges():
    """
    Create sample pledge users.
    
    Returns:
        list: List of created pledge users
    """
    sample_pledges = [
        {'name': 'Alice Johnson', 'email': 'alice@example.com'},
        {'name': 'Bob Smith', 'email': 'bob@example.com'},
        {'name': 'Carol Davis', 'email': 'carol@example.com'},
        {'name': 'David Wilson', 'email': 'david@example.com'},
    ]
    
    created_pledges = []
    
    for pledge_data in sample_pledges:
        # Check if pledge already exists
        existing = User.query.filter_by(email=pledge_data['email']).first()
        if existing:
            print(f"Pledge already exists: {pledge_data['email']}")
            created_pledges.append(existing)
            continue
        
        # Create pledge
        pledge = User(
            name=pledge_data['name'],
            email=pledge_data['email'],
            role='pledge'
        )
        pledge.set_password('pledge123')  # Default password for all pledges
        
        db.session.add(pledge)
        created_pledges.append(pledge)
        
        print(f"Created pledge: {pledge_data['name']} ({pledge_data['email']})")
    
    db.session.commit()
    return created_pledges


def create_sample_tasks(admin):
    """
    Create sample task templates.
    
    Args:
        admin: Admin user who created the tasks
        
    Returns:
        list: List of created tasks
    """
    sample_tasks = [
        {
            'title': 'Complete Orientation Module',
            'description': 'Watch all orientation videos and complete the quiz',
            'is_required': True
        },
        {
            'title': 'Attend Welcome Event',
            'description': 'Participate in the welcome event and meet other members',
            'is_required': True
        },
        {
            'title': 'Submit Personal Statement',
            'description': 'Write and submit a personal statement about your goals',
            'is_required': True
        },
        {
            'title': 'Coffee Chat with Senior Member',
            'description': 'Schedule and complete a coffee chat with a senior member',
            'is_required': False
        },
        {
            'title': 'Volunteer at Community Event',
            'description': 'Participate in a community service event',
            'is_required': False
        }
    ]
    
    created_tasks = []
    
    for task_data in sample_tasks:
        # Check if task already exists
        existing = Task.query.filter_by(title=task_data['title']).first()
        if existing:
            print(f"Task already exists: {task_data['title']}")
            created_tasks.append(existing)
            continue
        
        # Create task
        task = Task(
            title=task_data['title'],
            description=task_data['description'],
            is_required=task_data['is_required'],
            created_by=admin.id
        )
        
        db.session.add(task)
        created_tasks.append(task)
        
        print(f"Created task: {task_data['title']}")
    
    db.session.commit()
    return created_tasks


def assign_tasks_to_pledges(tasks, pledges):
    """
    Assign tasks to pledges.
    
    Args:
        tasks: List of tasks to assign
        pledges: List of pledges to assign tasks to
    """
    # Assign required tasks to all pledges
    required_tasks = [task for task in tasks if task.is_required]
    
    for pledge in pledges:
        for task in required_tasks:
            # Check if assignment already exists
            existing = UserTask.query.filter_by(user_id=pledge.id, task_id=task.id).first()
            if existing:
                continue
            
            # Create assignment
            user_task = UserTask(user_id=pledge.id, task_id=task.id)
            db.session.add(user_task)
            print(f"Assigned '{task.title}' to {pledge.name}")
    
    # Assign some optional tasks to random pledges
    optional_tasks = [task for task in tasks if not task.is_required]
    
    for i, task in enumerate(optional_tasks):
        # Assign to every other pledge
        for j, pledge in enumerate(pledges):
            if j % 2 == i % 2:  # Simple pattern for variety
                existing = UserTask.query.filter_by(user_id=pledge.id, task_id=task.id).first()
                if not existing:
                    user_task = UserTask(user_id=pledge.id, task_id=task.id)
                    db.session.add(user_task)
                    print(f"Assigned '{task.title}' to {pledge.name}")
    
    db.session.commit()


def create_sample_coffee_chats(pledges):
    """
    Create sample coffee chat logs.
    
    Args:
        pledges: List of pledges to create coffee chats for
    """
    sample_chats = [
        {'partner_name': 'John Senior', 'date': date.today(), 'notes': 'Great discussion about career goals'},
        {'partner_name': 'Sarah Mentor', 'date': date.today(), 'notes': 'Learned about industry trends'},
        {'partner_name': 'Mike Advisor', 'date': date.today(), 'notes': 'Discussed networking strategies'},
    ]
    
    for i, pledge in enumerate(pledges[:3]):  # Only for first 3 pledges
        chat_data = sample_chats[i]
        
        # Check if coffee chat already exists
        existing = CoffeeChat.query.filter_by(
            pledge_id=pledge.id, 
            partner_name=chat_data['partner_name']
        ).first()
        if existing:
            continue
        
        # Create coffee chat
        chat = CoffeeChat(
            pledge_id=pledge.id,
            partner_name=chat_data['partner_name'],
            date=chat_data['date'],
            notes=chat_data['notes']
        )
        
        db.session.add(chat)
        print(f"Created coffee chat for {pledge.name} with {chat_data['partner_name']}")
    
    db.session.commit()


def main():
    """
    Main function to run the seed script.
    """
    print("Starting database seeding...")
    
    # Create Flask app
    app = create_app()
    
    with app.app_context():
        # Create all tables
        print("Creating database tables...")
        db.create_all()
        
        # Create admin user
        print("\nCreating admin user...")
        admin = create_admin_user()
        
        # Create sample pledges
        print("\nCreating sample pledges...")
        pledges = create_sample_pledges()
        
        # Create sample tasks
        print("\nCreating sample tasks...")
        tasks = create_sample_tasks(admin)
        
        # Assign tasks to pledges
        print("\nAssigning tasks to pledges...")
        assign_tasks_to_pledges(tasks, pledges)
        
        # Create sample coffee chats
        print("\nCreating sample coffee chats...")
        create_sample_coffee_chats(pledges)
        
        print("\nDatabase seeding completed successfully!")
        print(f"\nAdmin login: {admin.email} / {os.environ.get('ADMIN_PASSWORD', 'admin123')}")
        print("Pledge login: alice@example.com / pledge123")
        print("Pledge login: bob@example.com / pledge123")


if __name__ == '__main__':
    main()
