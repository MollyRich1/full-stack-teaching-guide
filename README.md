# Pledge Tracker Mini

A complete, production-ready but beginner-friendly full-stack Flask application designed for teaching full-stack development to freshmen and sophomores. This project demonstrates end-to-end web development with minimal tooling complexity.

## 🎯 Overview

**Pledge Tracker Mini** is a task management system for fraternity/sorority pledge programs. It allows administrators to create and assign tasks to pledges, while pledges can track their progress and log coffee chats with members.

### Why This Architecture?

- **Flask + Jinja2**: Server-rendered templates for understanding the full request-response cycle
- **SQLAlchemy ORM**: Database abstraction without raw SQL complexity
- **Role-based Access**: Simple admin/pledge roles demonstrate authorization concepts
- **Monorepo Structure**: Clear separation of concerns with blueprints
- **Production Ready**: Includes deployment configuration for Render

## 🏗️ Architecture

```
Browser → Flask App → Database → Template → Response
    ↓         ↓          ↓         ↓
  HTML     Routes    SQLAlchemy  Jinja2
  CSS      Views     Models      Templates
  JS       Forms     Services    Bootstrap
```

### Tech Stack

- **Backend**: Flask (Python)
- **Database**: SQLite (dev) / PostgreSQL (prod)
- **ORM**: SQLAlchemy with Flask-Migrate
- **Authentication**: Flask-Login with session management
- **Frontend**: Bootstrap 5 (CDN) + Jinja2 templates
- **Deployment**: Render (Web Service + PostgreSQL)

## 🚀 Quick Start

### Prerequisites

- Python 3.8+
- Git

### Development Setup

1. **Clone and Setup**
   ```bash
   git clone <repository-url>
   cd pledge_tracker_mini
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

2. **Configure Environment**
   ```bash
   cp env.example .env
   # Edit .env with your settings
   ```

3. **Initialize Database**
   ```bash
   flask db init
   flask db migrate -m "Initial migration"
   flask db upgrade
   ```

   uv run flask db upgrade

4. **Seed Sample Data**
   ```bash
   python scripts/seed.py
   ```

   uv run python scripts/seed.py

5. **Run Development Server**
   ```bash
   flask run
   # or
   python run.py
   ```

6. **Access the Application**
   - Open http://localhost:5000
   - Admin login: `admin@pledgetracker.com` / `admin123`
   - Pledge login: `alice@example.com` / `pledge123`

### Using the Makefile

```bash
make setup      # Set up development environment
make run        # Run development server
make test       # Run tests
make seed       # Populate database
make clean      # Clean temporary files
```

## 🧪 Testing

```bash
# Run all tests
pytest

# Run specific test files
pytest tests/test_auth.py
pytest tests/test_tasks.py

# Run with coverage
pytest --cov=app
```

### Test Coverage

- **Smoke Tests**: Application startup and basic routes
- **Authentication**: Registration, login, logout, password hashing
- **Task Management**: CRUD operations, assignments, status updates
- **Authorization**: Role-based access control

## 📁 Project Structure

```
pledge_tracker_mini/
├── app.py                 # Flask application factory
├── config.py            # Environment configurations
├── requirements.txt      # Python dependencies
├── Procfile             # Render deployment config
├── run.py               # Local development entry point
├── env.example          # Environment variables template
├── .gitignore           # Git ignore rules
├── Makefile             # Development commands
├── pyproject.toml       # Project configuration
│
├── auth/                # Authentication blueprint
│   ├── __init__.py
│   ├── routes.py        # Login, register, logout routes
│   └── forms.py         # Authentication forms
│
├── admin/               # Admin functionality blueprint
│   ├── __init__.py
│   ├── routes.py        # Task management, assignments
│   └── forms.py         # Admin forms
│
├── pledge/              # Pledge functionality blueprint
│   ├── __init__.py
│   ├── routes.py        # Dashboard, task updates
│   └── forms.py         # Pledge forms
│
├── models/              # Database models
│   ├── __init__.py
│   ├── user.py          # User model with authentication
│   ├── task.py          # Task template model
│   ├── user_task.py     # Task assignment model
│   └── coffee_chat.py   # Coffee chat logging model
│
├── services/            # Business logic layer
│   ├── __init__.py
│   ├── task_service.py  # Task-related business logic
│   └── user_service.py  # User-related business logic
│
├── templates/           # Jinja2 templates
│   ├── base.html        # Base template with navigation
│   ├── macros.html      # Reusable template components
│   ├── auth/            # Authentication templates
│   ├── admin/           # Admin interface templates
│   ├── pledge/          # Pledge interface templates
│   ├── chats/           # Coffee chat templates
│   └── errors/          # Error page templates
│
├── static/              # Static assets
│   └── styles.css       # Custom CSS (Bootstrap via CDN)
│
├── scripts/             # Utility scripts
│   └── seed.py          # Database seeding script
│
├── tests/               # Test suite
│   ├── test_smoke.py    # Basic functionality tests
│   ├── test_auth.py    # Authentication tests
│   └── test_tasks.py    # Task management tests
│
└── instance/            # SQLite database (dev only)
```

## 🎓 Teaching Guide

### 90-120 Minute Crash Course Agenda

#### Part 1: Architecture & Setup (20 minutes)
1. **Project Overview** (5 min)
   - Explain the application purpose and features
   - Show the architecture diagram
   - Discuss the tech stack choices

2. **Project Structure Walkthrough** (10 min)
   - Navigate through the file structure
   - Explain the blueprint pattern
   - Show how models, views, and templates connect

3. **Development Setup** (5 min)
   - Set up virtual environment
   - Install dependencies
   - Run the application

#### Part 2: Data Flow Deep Dive (30 minutes)
1. **Request-Response Cycle** (10 min)
   - Trace a login request from browser to database
   - Show how Flask-Login manages sessions
   - Demonstrate template rendering

2. **Database Operations** (10 min)
   - Show SQLAlchemy models in action
   - Demonstrate CRUD operations
   - Explain relationships and foreign keys

3. **Authentication Flow** (10 min)
   - Walk through registration process
   - Show password hashing with Werkzeug
   - Demonstrate role-based access control

#### Part 3: Hands-On Development (40 minutes)
1. **Code Walkthrough** (15 min)
   - Read through key route functions
   - Explain form handling and validation
   - Show error handling patterns

2. **Live Coding Session** (15 min)
   - Add a new feature (e.g., task due dates)
   - Show the development workflow
   - Demonstrate testing approach

3. **Debugging Session** (10 min)
   - Introduce common errors and solutions
   - Show debugging techniques
   - Demonstrate logging and error handling

### Where to Set Breakpoints

**For Data Flow Understanding:**
- `app.py:create_app()` - Application initialization
- `auth/routes.py:login()` - Authentication flow
- `models/user.py:check_password()` - Password verification
- `admin/routes.py:create_task()` - CRUD operations

**For Template Rendering:**
- `templates/base.html` - Base template inheritance
- `templates/macros.html` - Reusable components
- `templates/pledge/dashboard.html` - Dynamic content

### Pair Programming Roles

**Frontend Developer:**
- Focus on templates and static assets
- Understand Bootstrap integration
- Work on user experience improvements

**Backend Developer:**
- Focus on routes and business logic
- Understand database operations
- Work on API endpoints and services

**Data Developer:**
- Focus on models and relationships
- Understand database design
- Work on data validation and constraints

**DevOps Developer:**
- Focus on deployment and configuration
- Understand environment management
- Work on testing and CI/CD

### AI Usage Guidelines

**✅ Good AI Usage:**
- Generate boilerplate code and templates
- Explain complex concepts and patterns
- Help with debugging and error resolution
- Suggest improvements and optimizations

**❌ Avoid AI Overuse:**
- Don't let AI write entire features without understanding
- Always explain what the AI-generated code does
- Use AI as a learning tool, not a replacement for understanding

## 🚀 Deployment to Render

### 1. Connect Repository
- Sign up at [render.com](https://render.com)
- Connect your GitHub repository
- Choose "Web Service" for the application

### 2. Configure Web Service
- **Build Command**: `pip install -r requirements.txt`
- **Start Command**: `gunicorn "app:create_app()"`
- **Python Version**: 3.11

### 3. Set Environment Variables
```
SECRET_KEY=your-secret-key-here
DATABASE_URL=postgresql://username:password@host:port/database
ADMIN_EMAIL=admin@pledgetracker.com
ADMIN_PASSWORD=your-admin-password
```

### 4. Add PostgreSQL Database
- Create a new PostgreSQL database in Render
- Copy the database URL to your environment variables

### 5. Run Migrations
```bash
# Connect to Render shell
render shell

# Run migrations
flask db upgrade

# Seed database
python scripts/seed.py
```

### 6. Deploy
- Click "Deploy" in your Render dashboard
- Monitor the deployment logs
- Access your live application!

## 🐛 Common Errors & Troubleshooting

### Database Issues
```bash
# Reset database
rm instance/pledge_tracker.db
flask db upgrade
python scripts/seed.py
```

### Migration Conflicts
```bash
# Reset migrations
rm -rf migrations/
flask db init
flask db migrate -m "Initial migration"
flask db upgrade
```

### Environment Variables
- Ensure `.env` file exists and is properly formatted
- Check that `SECRET_KEY` is set
- Verify database URL format

### Import Errors
- Ensure virtual environment is activated
- Check that all dependencies are installed
- Verify Python path includes project directory

## 🎯 Suggested Exercises

### Beginner Level
1. **Add Due Dates**: Add due date field to tasks and display in UI
2. **Task Filtering**: Add filters for required/optional tasks
3. **User Profiles**: Add user profile pages with task statistics

### Intermediate Level
1. **CSV Export**: Export task assignments to CSV
2. **Email Notifications**: Send email reminders for due tasks
3. **Task Categories**: Add categories to tasks (academic, social, etc.)

### Advanced Level
1. **Coffee Chats Module**: Complete the coffee chat functionality
2. **Analytics Dashboard**: Add charts and statistics for admins
3. **API Endpoints**: Create JSON API for mobile app integration

## 🔮 Next Steps: Turning This Into the Real Pledge Tracker

### Phase 1: Enhanced Features
- **Attendance Tracking**: Mark attendance at events
- **Milestone Management**: Track required milestones
- **Document Upload**: Allow file uploads for task completion
- **Notification System**: Email and SMS reminders

### Phase 2: Advanced Functionality
- **Calendar Integration**: Sync with Google Calendar
- **Mobile App**: React Native or Flutter app
- **Analytics**: Advanced reporting and insights
- **Integration**: Connect with existing fraternity systems

### Phase 3: Scale & Security
- **Performance**: Database optimization and caching
- **Security**: Enhanced authentication and authorization
- **Monitoring**: Application monitoring and logging
- **Backup**: Automated database backups

## 📚 Learning Resources

### Flask Documentation
- [Flask Official Docs](https://flask.palletsprojects.com/)
- [SQLAlchemy Documentation](https://docs.sqlalchemy.org/)
- [Jinja2 Templates](https://jinja.palletsprojects.com/)

### Web Development Concepts
- [HTTP Methods and Status Codes](https://developer.mozilla.org/en-US/docs/Web/HTTP)
- [Database Design Principles](https://www.lucidchart.com/pages/database-diagram/database-design)
- [Authentication vs Authorization](https://auth0.com/intro-to-iam/what-is-the-difference-between-authentication-and-authorization)

### Deployment and DevOps
- [Render Documentation](https://render.com/docs)
- [PostgreSQL Documentation](https://www.postgresql.org/docs/)
- [Git Best Practices](https://www.atlassian.com/git/tutorials/comparing-workflows)

## 🤝 Contributing

This project is designed for educational purposes. Contributions that improve the learning experience are welcome:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new functionality
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🆘 Support

For questions or issues:
- Check the troubleshooting section above
- Review the test files for usage examples
- Create an issue in the repository
- Contact the instructor for clarification

---

**Happy Coding! 🚀**

This project demonstrates that full-stack development doesn't have to be complicated. With the right tools and understanding, you can build production-ready applications that solve real problems.
