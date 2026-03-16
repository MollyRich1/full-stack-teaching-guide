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
	uv sync
	@echo "Virtual environment created and dependencies installed."
	@echo "Copy env.example to .env and configure your settings"

# Run development server
run:
	@echo "Starting development server..."
	uv run flask run --debug

# Run tests
test:
	@echo "Running tests..."
	uv run pytest -v

# Run linting
lint:
	@echo "Running code linting..."
	uv run flake8 .
	uv run black .

# Seed database with sample data
seed:
	@echo "Seeding database with sample data..."
	uv run python scripts/seed.py

# Database operations
db-init:
	@echo "Initializing database migrations..."
	uv run flask db init

db-migrate:
	@echo "Creating new migration..."
	uv run flask db migrate -m "Auto migration"

db-upgrade:
	@echo "Applying database migrations..."
	uv run flask db upgrade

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
	@echo "1. Copy environment file: cp env.example .env"
	@echo "2. Initialize database: make db-init"
	@echo "3. Apply migrations: make db-upgrade"
	@echo "4. Seed database: make seed"
	@echo "5. Run development server: make run"
