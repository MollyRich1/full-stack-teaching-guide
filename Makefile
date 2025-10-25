# Makefile for Pledge Tracker Mini
# Provides convenient commands for development and deployment

.PHONY: help setup run test lint seed clean

# Default target
help:
	@echo "Pledge Tracker Mini - Available Commands:"
	@echo ""
	@echo "Setup & Development:"
	@echo "  setup     - Set up development environment"
	@echo "  run       - Run the development server"
	@echo "  seed      - Populate database with sample data"
	@echo ""
	@echo "Testing & Quality:"
	@echo "  test      - Run all tests"
	@echo "  lint      - Run code linting"
	@echo ""
	@echo "Database:"
	@echo "  db-init   - Initialize database migrations"
	@echo "  db-migrate - Create new migration"
	@echo "  db-upgrade - Apply migrations"
	@echo ""
	@echo "Cleanup:"
	@echo "  clean     - Clean up temporary files"

# Set up development environment
setup:
	@echo "Setting up development environment..."
	python -m venv venv
	@echo "Virtual environment created. Activate it with: source venv/bin/activate"
	@echo "Then run: pip install -r requirements.txt"
	@echo "Copy env.example to .env and configure your settings"

# Run development server
run:
	@echo "Starting development server..."
	flask run --debug

# Run tests
test:
	@echo "Running tests..."
	pytest -v

# Run linting
lint:
	@echo "Running code linting..."
	@echo "Note: Install flake8 or black for linting"
	@echo "pip install flake8 black"
	@echo "flake8 ."
	@echo "black ."

# Seed database with sample data
seed:
	@echo "Seeding database with sample data..."
	python scripts/seed.py

# Database operations
db-init:
	@echo "Initializing database migrations..."
	flask db init

db-migrate:
	@echo "Creating new migration..."
	flask db migrate -m "Auto migration"

db-upgrade:
	@echo "Applying database migrations..."
	flask db upgrade

# Clean up temporary files
clean:
	@echo "Cleaning up temporary files..."
	find . -type f -name "*.pyc" -delete
	find . -type d -name "__pycache__" -delete
	find . -type d -name "*.egg-info" -exec rm -rf {} +
	rm -rf build/
	rm -rf dist/
	rm -rf .pytest_cache/
	rm -rf htmlcov/
	rm -rf .coverage

# Full setup for new developers
dev-setup: setup
	@echo "Full development setup complete!"
	@echo ""
	@echo "Next steps:"
	@echo "1. Activate virtual environment: source venv/bin/activate"
	@echo "2. Install dependencies: pip install -r requirements.txt"
	@echo "3. Copy environment file: cp env.example .env"
	@echo "4. Initialize database: make db-init"
	@echo "5. Apply migrations: make db-upgrade"
	@echo "6. Seed database: make seed"
	@echo "7. Run development server: make run"
