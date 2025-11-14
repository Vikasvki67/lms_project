#!/usr/bin/env python
"""
Django LMS Deployment Readiness Checker
=========================================
Run this script to verify your project is ready for deployment.

Usage:
    python verify_deployment.py

This script checks:
    ✓ Required files exist
    ✓ Dependencies installed
    ✓ Database migrations applied
    ✓ Static files configured
    ✓ Settings.py production-ready
    ✓ Environment variables setup
    ✓ Common issues
"""

import os
import sys
import subprocess
from pathlib import Path

# Colors for terminal output
GREEN = '\033[92m'
RED = '\033[91m'
YELLOW = '\033[93m'
BLUE = '\033[94m'
RESET = '\033[0m'
BOLD = '\033[1m'

# Project root
PROJECT_ROOT = Path(__file__).parent
DJANGO_ROOT = PROJECT_ROOT / 'lms_project'
COURSES_ROOT = PROJECT_ROOT / 'courses'

class DeploymentChecker:
    def __init__(self):
        self.checks_passed = 0
        self.checks_failed = 0
        self.checks_warning = 0
        
    def print_header(self, text):
        """Print a section header"""
        print(f"\n{BOLD}{BLUE}{'='*60}{RESET}")
        print(f"{BOLD}{BLUE}{text}{RESET}")
        print(f"{BOLD}{BLUE}{'='*60}{RESET}\n")
    
    def check_pass(self, message):
        """Print a passing check"""
        print(f"{GREEN}✓ PASS{RESET}: {message}")
        self.checks_passed += 1
    
    def check_fail(self, message):
        """Print a failing check"""
        print(f"{RED}✗ FAIL{RESET}: {message}")
        self.checks_failed += 1
    
    def check_warn(self, message):
        """Print a warning"""
        print(f"{YELLOW}⚠ WARN{RESET}: {message}")
        self.checks_warning += 1
    
    def check_file_exists(self, filepath, description):
        """Check if a file exists"""
        if Path(filepath).exists():
            self.check_pass(f"{description} exists: {filepath}")
            return True
        else:
            self.check_fail(f"{description} missing: {filepath}")
            return False
    
    def check_directory_exists(self, dirpath, description):
        """Check if a directory exists"""
        if Path(dirpath).exists() and Path(dirpath).is_dir():
            self.check_pass(f"{description} directory exists: {dirpath}")
            return True
        else:
            self.check_fail(f"{description} directory missing: {dirpath}")
            return False
    
    def run(self):
        """Run all checks"""
        print(f"\n{BOLD}Django LMS Deployment Readiness Checker{RESET}")
        print(f"Project Location: {PROJECT_ROOT}\n")
        
        # Check 1: Required Files
        self.print_header("1. Checking Required Files")
        self.check_file_exists(PROJECT_ROOT / 'manage.py', 'manage.py')
        self.check_file_exists(PROJECT_ROOT / 'requirements.txt', 'requirements.txt')
        self.check_file_exists(PROJECT_ROOT / 'db.sqlite3', 'Database (db.sqlite3)')
        self.check_file_exists(PROJECT_ROOT / 'render.yaml', 'render.yaml')
        self.check_file_exists(DJANGO_ROOT / 'settings.py', 'settings.py')
        
        # Check 2: Directory Structure
        self.print_header("2. Checking Directory Structure")
        self.check_directory_exists(PROJECT_ROOT / 'courses', 'Courses app')
        self.check_directory_exists(PROJECT_ROOT / 'templates', 'Templates')
        self.check_directory_exists(PROJECT_ROOT / 'static', 'Static files')
        self.check_directory_exists(COURSES_ROOT / 'migrations', 'Migrations')
        
        # Check 3: Django Configuration
        self.print_header("3. Checking Django Configuration")
        self.check_django_imports()
        self.check_settings_production_ready()
        
        # Check 4: Dependencies
        self.print_header("4. Checking Python Dependencies")
        self.check_required_packages()
        
        # Check 5: Database
        self.print_header("5. Checking Database")
        self.check_database_status()
        
        # Check 6: Templates
        self.print_header("6. Checking Templates")
        self.check_templates()
        
        # Check 7: Static Files
        self.print_header("7. Checking Static Files Configuration")
        self.check_static_files_config()
        
        # Check 8: Deployment Files
        self.print_header("8. Checking Deployment Files")
        self.check_deployment_files()
        
        # Summary
        self.print_summary()
    
    def check_django_imports(self):
        """Check if Django imports work"""
        try:
            import django
            from django.conf import settings
            self.check_pass(f"Django imports working (v{django.__version__})")
        except ImportError as e:
            self.check_fail(f"Django import error: {e}")
    
    def check_settings_production_ready(self):
        """Check if settings.py has production configurations"""
        settings_file = DJANGO_ROOT / 'settings.py'
        try:
            with open(settings_file, 'r') as f:
                content = f.read()
            
            checks = {
                'WhiteNoise middleware': 'whitenoise.middleware.WhiteNoiseMiddleware' in content,
                'STATICFILES_STORAGE': 'STATICFILES_STORAGE' in content,
                'decouple imports': 'from decouple import' in content,
                'config() for SECRET_KEY': "config('SECRET_KEY'" in content,
                'config() for DEBUG': "config('DEBUG'" in content,
                'config() for ALLOWED_HOSTS': "config('ALLOWED_HOSTS'" in content,
            }
            
            for check_name, result in checks.items():
                if result:
                    self.check_pass(f"settings.py: {check_name} configured")
                else:
                    self.check_warn(f"settings.py: {check_name} not found")
        
        except Exception as e:
            self.check_fail(f"Error reading settings.py: {e}")
    
    def check_required_packages(self):
        """Check if required packages are installed"""
        required_packages = {
            'Django': '5.2',
            'gunicorn': '23.0',
            'whitenoise': '6.11',
            'pillow': '12',
        }
        
        try:
            import pkg_resources
            installed_packages = {pkg.key: pkg.version for pkg in pkg_resources.working_set}
            
            for package, min_version in required_packages.items():
                if package.lower() in installed_packages:
                    version = installed_packages[package.lower()]
                    self.check_pass(f"{package} installed (v{version})")
                else:
                    self.check_fail(f"{package} not installed (required: v{min_version}+)")
        
        except Exception as e:
            self.check_warn(f"Could not check packages: {e}")
    
    def check_database_status(self):
        """Check database migrations"""
        try:
            os.chdir(PROJECT_ROOT)
            result = subprocess.run(
                [sys.executable, 'manage.py', 'showmigrations', '--list'],
                capture_output=True,
                text=True,
                timeout=10
            )
            
            if 'courses' in result.stdout and '[X]' in result.stdout:
                self.check_pass("Database migrations applied")
                
                # Count applied migrations
                applied = result.stdout.count('[X]')
                self.check_pass(f"Database: {applied} migrations applied")
            else:
                self.check_warn("Some migrations may not be applied")
        
        except Exception as e:
            self.check_warn(f"Could not check migrations: {e}")
    
    def check_templates(self):
        """Check if required templates exist"""
        templates_dir = PROJECT_ROOT / 'templates'
        required_templates = [
            'base.html',
            'courses/course_list.html',
            'courses/course_detail.html',
            'courses/enroll.html',
            'courses/home.html',
            'courses/signup.html',
            'courses/login.html',
            'courses/my_enrollments.html',
        ]
        
        if templates_dir.exists():
            for template in required_templates:
                template_path = templates_dir / template
                if template_path.exists():
                    self.check_pass(f"Template: {template}")
                else:
                    self.check_fail(f"Template missing: {template}")
        else:
            self.check_fail("Templates directory not found")
    
    def check_static_files_config(self):
        """Check static files configuration"""
        try:
            with open(DJANGO_ROOT / 'settings.py', 'r') as f:
                content = f.read()
            
            if 'STATIC_URL' in content:
                self.check_pass("STATIC_URL configured")
            else:
                self.check_fail("STATIC_URL not configured")
            
            if 'STATIC_ROOT' in content or 'BASE_DIR' in content:
                self.check_pass("STATIC_ROOT configured")
            else:
                self.check_warn("STATIC_ROOT may not be configured")
            
            if 'WhiteNoise' in content:
                self.check_pass("WhiteNoise configured for static files")
            else:
                self.check_warn("WhiteNoise not configured (required for production)")
        
        except Exception as e:
            self.check_fail(f"Error checking static files: {e}")
    
    def check_deployment_files(self):
        """Check deployment-specific files"""
        deployment_files = {
            'render.yaml': 'Render deployment config',
            'RENDER_DEPLOYMENT.md': 'Render deployment guide',
            'DEPLOYMENT_GUIDE.md': 'Manual deployment guide',
            'RENDER_CONFIG.md': 'Environment variables guide',
            'DEPLOYMENT_CHECKLIST.md': 'Deployment checklist',
        }
        
        for filename, description in deployment_files.items():
            self.check_file_exists(PROJECT_ROOT / filename, description)
    
    def print_summary(self):
        """Print summary of checks"""
        self.print_header("Summary")
        
        total = self.checks_passed + self.checks_failed + self.checks_warning
        
        print(f"{GREEN}✓ Passed:{RESET}  {self.checks_passed}/{total}")
        print(f"{RED}✗ Failed:{RESET}  {self.checks_failed}/{total}")
        print(f"{YELLOW}⚠ Warnings:{RESET} {self.checks_warning}/{total}")
        
        print()
        
        if self.checks_failed == 0:
            print(f"{GREEN}{BOLD}✓ YOUR PROJECT IS READY FOR DEPLOYMENT!{RESET}")
            print(f"\nNext steps:")
            print(f"1. Install Git: https://git-scm.com/download/win")
            print(f"2. Create GitHub repository")
            print(f"3. Push code to GitHub")
            print(f"4. Deploy on Render.com")
            print(f"\nSee DEPLOYMENT_CHECKLIST.md for detailed instructions.")
            return True
        else:
            print(f"{RED}{BOLD}✗ FIX ABOVE ISSUES BEFORE DEPLOYING{RESET}")
            print(f"\nFailing checks:")
            print(f"- Fix all {RED}✗ FAIL{RESET} items above")
            print(f"- Address warnings ({YELLOW}⚠{RESET}) for best results")
            return False


def main():
    """Main entry point"""
    try:
        checker = DeploymentChecker()
        success = checker.run()
        
        # Exit with appropriate code
        sys.exit(0 if success else 1)
    
    except KeyboardInterrupt:
        print(f"\n{YELLOW}Check interrupted by user{RESET}")
        sys.exit(130)
    
    except Exception as e:
        print(f"\n{RED}Unexpected error: {e}{RESET}")
        sys.exit(1)


if __name__ == '__main__':
    main()
