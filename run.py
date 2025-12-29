#!/usr/bin/env python3
"""
Restaurant Review Dashboard - Startup Script
"""

import sys
import os

def check_dependencies():
    """Check if all required dependencies are available"""
    try:
        import flask
        import requests
        import vaderSentiment
        print("✓ All dependencies are available")
        return True
    except ImportError as e:
        print(f"✗ Missing dependency: {e}")
        print("Please install dependencies with: pip install -r requirements.txt")
        return False

def main():
    """Main startup function"""
    print("Restaurant Review Dashboard")
    print("=" * 40)
    
    # Check dependencies
    if not check_dependencies():
        sys.exit(1)
    
    # Import and run the Flask app
    try:
        from app import app
        print("✓ Flask application loaded successfully")
        print("Starting server on http://localhost:8000")
        print("Press Ctrl+C to stop the server")
        print("-" * 40)
        
        app.run(host='0.0.0.0', port=8000, debug=True)
        
    except Exception as e:
        print(f"✗ Error starting application: {e}")
        sys.exit(1)

if __name__ == '__main__':
    main()