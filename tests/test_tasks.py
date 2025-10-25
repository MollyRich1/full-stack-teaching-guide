"""
Task management tests.

These tests verify task creation, assignment, and status updates
for both admin and pledge users.
"""

import pytest
from app import create_app, db
from models.user import User
from models.task import Task
from models.user_task import UserTask


@pytest.fixture
def app():
    """Create application for testing."""
    app = create_app('testing')
    app.config['TESTING'] = True
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
    app.config['WTF_CSRF_ENABLED'] = False  # Disable CSRF for testing
    
    with app.app_context():
        db.create_all()
        yield app
        db.drop_all()


@pytest.fixture
def client(app):
    """Create test client."""
    return app.test_client()


@pytest.fixture
def admin_user(app):
    """Create admin user for testing."""
    with app.app_context():
        admin = User(name='Admin User', email='admin@example.com', role='admin')
        admin.set_password('admin123')
        db.session.add(admin)
        db.session.commit()
        return admin


@pytest.fixture
def pledge_user(app):
    """Create pledge user for testing."""
    with app.app_context():
        pledge = User(name='Pledge User', email='pledge@example.com', role='pledge')
        pledge.set_password('pledge123')
        db.session.add(pledge)
        db.session.commit()
        return pledge


@pytest.fixture
def sample_task(app, admin_user):
    """Create sample task for testing."""
    with app.app_context():
        task = Task(
            title='Test Task',
            description='A test task description',
            is_required=True,
            created_by=admin_user.id
        )
        db.session.add(task)
        db.session.commit()
        return task


def test_admin_can_create_task(client, admin_user):
    """Test that admin can create tasks."""
    # Login as admin
    client.post('/auth/login', data={
        'email': 'admin@example.com',
        'password': 'admin123'
    })
    
    # Create task
    response = client.post('/admin/tasks/create', data={
        'title': 'New Task',
        'description': 'Task description',
        'is_required': True
    })
    
    # Should redirect after successful creation
    assert response.status_code == 302
    
    # Verify task was created
    with client.application.app_context():
        task = Task.query.filter_by(title='New Task').first()
        assert task is not None
        assert task.created_by == admin_user.id


def test_pledge_cannot_access_admin_routes(client, pledge_user):
    """Test that pledges cannot access admin routes."""
    # Login as pledge
    client.post('/auth/login', data={
        'email': 'pledge@example.com',
        'password': 'pledge123'
    })
    
    # Try to access admin route
    response = client.get('/admin/tasks')
    assert response.status_code == 302  # Should redirect (access denied)


def test_task_assignment(client, admin_user, pledge_user, sample_task):
    """Test task assignment functionality."""
    # Login as admin
    client.post('/auth/login', data={
        'email': 'admin@example.com',
        'password': 'admin123'
    })
    
    # Assign task to pledge
    response = client.post('/admin/assign', data={
        'task': sample_task.id,
        'users': [pledge_user.id]
    })
    
    # Should redirect after successful assignment
    assert response.status_code == 302
    
    # Verify assignment was created
    with client.application.app_context():
        assignment = UserTask.query.filter_by(
            user_id=pledge_user.id,
            task_id=sample_task.id
        ).first()
        assert assignment is not None
        assert assignment.status == 'todo'


def test_pledge_can_view_assigned_tasks(client, pledge_user, sample_task):
    """Test that pledge can view assigned tasks."""
    # Create assignment
    with client.application.app_context():
        assignment = UserTask(user_id=pledge_user.id, task_id=sample_task.id)
        db.session.add(assignment)
        db.session.commit()
    
    # Login as pledge
    client.post('/auth/login', data={
        'email': 'pledge@example.com',
        'password': 'pledge123'
    })
    
    # Access pledge dashboard
    response = client.get('/pledge/')
    assert response.status_code == 200
    assert b'Test Task' in response.data


def test_pledge_can_update_task_status(client, pledge_user, sample_task):
    """Test that pledge can update task status."""
    # Create assignment
    with client.application.app_context():
        assignment = UserTask(user_id=pledge_user.id, task_id=sample_task.id)
        db.session.add(assignment)
        db.session.commit()
    
    # Login as pledge
    client.post('/auth/login', data={
        'email': 'pledge@example.com',
        'password': 'pledge123'
    })
    
    # Update task status
    response = client.post(f'/pledge/tasks/{assignment.id}/update-status', data={
        'status': 'in_progress'
    })
    
    # Should redirect after successful update
    assert response.status_code == 302
    
    # Verify status was updated
    with client.application.app_context():
        updated_assignment = UserTask.query.get(assignment.id)
        assert updated_assignment.status == 'in_progress'


def test_task_creation_validation(client, admin_user):
    """Test task creation form validation."""
    # Login as admin
    client.post('/auth/login', data={
        'email': 'admin@example.com',
        'password': 'admin123'
    })
    
    # Try to create task with missing title
    response = client.post('/admin/tasks/create', data={
        'title': '',  # Empty title
        'description': 'Task description',
        'is_required': True
    })
    
    # Should stay on form page with validation error
    assert response.status_code == 200
    assert b'This field is required' in response.data


def test_task_deletion(client, admin_user, sample_task):
    """Test task deletion functionality."""
    # Login as admin
    client.post('/auth/login', data={
        'email': 'admin@example.com',
        'password': 'admin123'
    })
    
    # Delete task
    response = client.post(f'/admin/tasks/{sample_task.id}/delete')
    
    # Should redirect after successful deletion
    assert response.status_code == 302
    
    # Verify task was deleted
    with client.application.app_context():
        task = Task.query.get(sample_task.id)
        assert task is None
