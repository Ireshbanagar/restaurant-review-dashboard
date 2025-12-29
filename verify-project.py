#!/usr/bin/env python3
"""
Project Verification Script
Verifies that all components of the Restaurant Review Dashboard are working correctly.
"""

import os
import sys
import importlib.util
import subprocess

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

def check_directory_structure():
    """Check if the required directory structure exists."""
    print("\n📁 Directory Structure:")
    directories = [
        ("static", "Static files directory"),
        ("static/css", "CSS files directory"),
        ("static/js", "JavaScript files directory"),
        ("templates", "HTML templates directory"),
        (".kiro", "Kiro specifications directory"),
        (".kiro/specs", "Specs directory"),
        (".kiro/specs/restaurant-review-dashboard", "Project specs directory")
    ]
    
    all_dirs_exist = True
    for dirpath, description in directories:
        if os.path.exists(dirpath) and os.path.isdir(dirpath):
            print(f"✅ {description}: {dirpath}")
        else:
            print(f"❌ {description}: {dirpath} - NOT FOUND")
            all_dirs_exist = False
    
    return all_dirs_exist

def check_git_repository():
    """Check if Git repository is properly initialized."""
    print("\n🔧 Git Repository:")
    if os.path.exists('.git'):
        print("✅ Git repository: Initialized")
        try:
            result = subprocess.run(['git', 'status', '--porcelain'], 
                                  capture_output=True, text=True, timeout=10)
            if result.returncode == 0:
                print("✅ Git status: Working")
                return True
            else:
                print("❌ Git status: Error")
                return False
        except Exception as e:
            print(f"❌ Git command failed: {str(e)}")
            return False
    else:
        print("❌ Git repository: Not initialized")
        return False

def check_flask_app():
    """Check if Flask app can be imported and basic routes exist."""
    print("\n🌐 Flask Application:")
    try:
        spec = importlib.util.spec_from_file_location("app", "app.py")
        app_module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(app_module)
        
        if hasattr(app_module, 'app'):
            print("✅ Flask app: Created successfully")
            
            # Check if routes are defined
            routes = []
            for rule in app_module.app.url_map.iter_rules():
                routes.append(rule.rule)
            
            expected_routes = ['/', '/api/restaurants', '/api/metrics', '/health']
            missing_routes = []
            
            for route in expected_routes:
                if route in routes:
                    print(f"✅ Route {route}: Defined")
                else:
                    print(f"❌ Route {route}: Missing")
                    missing_routes.append(route)
            
            return len(missing_routes) == 0
        else:
            print("❌ Flask app: Not found in app.py")
            return False
            
    except Exception as e:
        print(f"❌ Flask app: Import failed - {str(e)}")
        return False

def main():
    """Main verification function."""
    print("🔍 Restaurant Review Dashboard - Project Verification")
    print("=" * 60)
    
    all_good = True
    
    # Check directory structure
    if not check_directory_structure():
        all_good = False
    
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
        (".gitignore", "Git ignore rules"),
        ("GITHUB_SETUP.md", "GitHub setup instructions")
    ]
    
    for filepath, description in doc_files:
        if not check_file_exists(filepath, description):
            all_good = False
    
    # Check specification files
    print("\n📋 Specification Files:")
    spec_files = [
        (".kiro/specs/restaurant-review-dashboard/requirements.md", "Requirements document"),
        (".kiro/specs/restaurant-review-dashboard/design.md", "Design document"),
        (".kiro/specs/restaurant-review-dashboard/tasks.md", "Tasks document")
    ]
    
    for filepath, description in spec_files:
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
    
    # Check Flask application
    if not check_flask_app():
        all_good = False
    
    # Check dependencies
    print("\n📦 Dependencies Check:")
    dependencies = [
        ("flask", "Flask"),
        ("requests", "Requests"),
        ("vaderSentiment", "VADER Sentiment")
    ]
    
    for module_name, display_name in dependencies:
        try:
            __import__(module_name)
            print(f"✅ {display_name}: Available")
        except ImportError:
            print(f"❌ {display_name}: Not installed")
            all_good = False
    
    # Check Git repository
    if not check_git_repository():
        all_good = False
    
    # Check file sizes and content
    print("\n📊 File Content Verification:")
    content_checks = [
        ("README.md", 1000, "README should be comprehensive"),
        ("app.py", 500, "Flask app should have substantial code"),
        ("static/css/glassmorphism.css", 1000, "CSS should have glassmorphism styles"),
        ("templates/dashboard.html", 500, "HTML template should be complete")
    ]
    
    for filepath, min_size, description in content_checks:
        if os.path.exists(filepath):
            size = os.path.getsize(filepath)
            if size >= min_size:
                print(f"✅ {description}: {filepath} ({size} bytes)")
            else:
                print(f"⚠️  {description}: {filepath} ({size} bytes) - May be incomplete")
        else:
            print(f"❌ {description}: {filepath} - File missing")
            all_good = False
    
    # Final status
    print("\n" + "=" * 60)
    if all_good:
        print("🎉 PROJECT VERIFICATION SUCCESSFUL!")
        print("✅ All components are present and working")
        print("🚀 Ready for GitHub upload and deployment")
        print("\nNext steps:")
        print("1. Follow GITHUB_SETUP.md to upload to GitHub")
        print("2. Test the application: python app.py")
        print("3. Access dashboard: http://localhost:8000")
        print("4. Check health endpoint: http://localhost:8000/health")
    else:
        print("⚠️  PROJECT VERIFICATION FAILED!")
        print("❌ Some components are missing or broken")
        print("🔧 Please fix the issues above before proceeding")
        print("\nCommon fixes:")
        print("- Install dependencies: pip install -r requirements.txt")
        print("- Check file permissions and paths")
        print("- Verify Python modules can be imported")
    
    print("=" * 60)
    return all_good

if __name__ == "__main__":
    try:
        success = main()
        sys.exit(0 if success else 1)
    except KeyboardInterrupt:
        print("\n\n⚠️  Verification interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n\n❌ Verification failed with error: {str(e)}")
        sys.exit(1)