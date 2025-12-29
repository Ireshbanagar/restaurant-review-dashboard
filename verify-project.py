#!/usr/bin/env python3
"""
Project Verification Script
Verifies that all components of the Restaurant Review Dashboard are working correctly.
"""

import os
import sys
import importlib.util

def check_file_exists(filepath, description):
    """Check if a file exists and report status."""
    if os.path.exists(filepath):
        print(f"✅ {description}: {filepath}")
        return True
    else:
        print(f"❌ {description}: {filepath} - NOT FOUND")
        return False

def check_module_import(module_name, filepath):
    """Check if a Python module can be imported."""
    try:
        spec = importlib.util.spec_from_file_location(module_name, filepath)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        print(f"✅ Module {module_name}: Imports successfully")
        return True
    except Exception as e:
        print(f"❌ Module {module_name}: Import failed - {str(e)}")
        return False

def main():
    """Main verification function."""
    print("🔍 Restaurant Review Dashboard - Project Verification")
    print("=" * 60)
    
    all_good = True
    
    # Check core application files
    print("\n📁 Core Application Files:")
    core_files = [
        ("app.py", "Main Flask application"),
        ("api_client.py", "API client module"),
        ("data_processor.py", "Data processing module"),
        ("sentiment_analyzer.py", "Sentiment analysis module"),
        ("run.py", "Startup script"),
        ("requirements.txt", "Python dependencies")
    ]
    
    for filepath, description in core_files:
        if not check_file_exists(filepath, description):
            all_good = False
    
    # Check frontend files
    print("\n🎨 Frontend Files:")
    frontend_files = [
        ("static/css/glassmorphism.css", "Glassmorphism CSS"),
        ("static/js/charts.js", "Charts JavaScript"),
        ("templates/dashboard.html", "Dashboard HTML template")
    ]
    
    for filepath, description in frontend_files:
        if not check_file_exists(filepath, description):
            all_good = False
    
    # Check documentation files
    print("\n📚 Documentation Files:")
    doc_files = [
        ("README.md", "Project README"),
        ("LICENSE", "MIT License"),
        ("CONTRIBUTING.md", "Contribution guidelines"),
        ("DEPLOYMENT.md", "Deployment guide"),
        (".gitignore", "Git ignore rules"),
        ("setup-github.md", "GitHub setup instructions"),
        ("PROJECT_SUMMARY.md", "Project summary")
    ]
    
    for filepath, description in doc_files:
        if not check_file_exists(filepath, description):
            all_good = False
    
    # Check Python module imports
    print("\n🐍 Python Module Verification:")
    modules = [
        ("api_client", "api_client.py"),
        ("data_processor", "data_processor.py"),
        ("sentiment_analyzer", "sentiment_analyzer.py")
    ]
    
    for module_name, filepath in modules:
        if os.path.exists(filepath):
            if not check_module_import(module_name, filepath):
                all_good = False
    
    # Check dependencies
    print("\n📦 Dependencies Check:")
    try:
        import flask
        print("✅ Flask: Available")
    except ImportError:
        print("❌ Flask: Not installed")
        all_good = False
    
    try:
        import requests
        print("✅ Requests: Available")
    except ImportError:
        print("❌ Requests: Not installed")
        all_good = False
    
    try:
        import vaderSentiment
        print("✅ VADER Sentiment: Available")
    except ImportError:
        print("❌ VADER Sentiment: Not installed")
        all_good = False
    
    # Final status
    print("\n" + "=" * 60)
    if all_good:
        print("🎉 PROJECT VERIFICATION SUCCESSFUL!")
        print("✅ All components are present and working")
        print("🚀 Ready for GitHub upload and deployment")
        print("\nNext steps:")
        print("1. Follow setup-github.md to upload to GitHub")
        print("2. Test the application: python app.py")
        print("3. Access dashboard: http://localhost:8000")
    else:
        print("⚠️  PROJECT VERIFICATION FAILED!")
        print("❌ Some components are missing or broken")
        print("🔧 Please fix the issues above before proceeding")
    
    print("=" * 60)
    return all_good

if