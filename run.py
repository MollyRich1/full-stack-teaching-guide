"""
Local development entry point.

This script provides a simple way to run the Flask application
in development mode with proper configuration.
"""

from app import create_app
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

if __name__ == '__main__':
    app = create_app('development')
    app.run(debug=True, host='0.0.0.0', port=5000)
