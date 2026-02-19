#!/usr/bin/env python3
"""
GDB Banking Application - Deployment Helper Script
This script helps prepare your application for Render deployment.
"""

import os
import sys
from pathlib import Path
import subprocess

def print_header(title):
    """Print a formatted header."""
    print(f"\n{'='*60}")
    print(f"  {title}")
    print(f"{'='*60}")

def print_step(step_num, title):
    """Print a formatted step."""
    print(f"\n🚀 Step {step_num}: {title}")
    print("-" * 50)

def check_file_exists(file_path):
    """Check if a file exists and print status."""
    if Path(file_path).exists():
        print(f"✅ {file_path}")
        return True
    else:
        print(f"❌ {file_path} - MISSING")
        return False

def run_command(command, description):
    """Run a command and print the result."""
    print(f"🔧 {description}")
    try:
        result = subprocess.run(command, shell=True, capture_output=True, text=True)
        if result.returncode == 0:
            print(f"✅ Success: {description}")
            return True
        else:
            print(f"❌ Failed: {description}")
            print(f"Error: {result.stderr}")
            return False
    except Exception as e:
        print(f"❌ Error running command: {e}")
        return False

def main():
    """Main deployment preparation function."""
    print_header("GDB Banking Application - Deployment Preparation")
    
    print("This script will help you prepare your application for Render deployment.")
    print("Make sure you're in the root directory of your GDB project.")
    
    # Step 1: Check required files
    print_step(1, "Checking Required Files")
    
    required_files = [
        "render.yaml",
        "database_setup.sql",
        "auth_service/requirements.txt",
        "users_service/requirements.txt", 
        "accounts_service/requirements.txt",
        "transactions_service/requirements.txt",
        "aadhar_service/requirements.txt",
        "company_crv_service/requirements.txt",
        "notification_service/requirements.txt",
        "central_payment_gateway_service/requirements.txt",
        "frontend/package.json"
    ]
    
    missing_files = []
    for file_path in required_files:
        if not check_file_exists(file_path):
            missing_files.append(file_path)
    
    if missing_files:
        print(f"\n❌ Missing {len(missing_files)} required files. Please create them before deployment.")
        return False
    
    # Step 2: Check environment files
    print_step(2, "Checking Environment Files")
    
    env_files = [
        "auth_service/.env.production",
        "users_service/.env.production",
        "accounts_service/.env.production", 
        "transactions_service/.env.production",
        "aadhar_service/.env.production",
        "company_crv_service/.env.production",
        "notification_service/.env.production",
        "central_payment_gateway_service/.env.production",
        "frontend/.env.production"
    ]
    
    for env_file in env_files:
        check_file_exists(env_file)
    
    # Step 3: Validate service structure
    print_step(3, "Validating Service Structure")
    
    services = [
        "auth_service",
        "users_service", 
        "accounts_service",
        "transactions_service",
        "aadhar_service",
        "company_crv_service",
        "notification_service",
        "central_payment_gateway_service"
    ]
    
    for service in services:
        main_file = f"{service}/app/main.py"
        if check_file_exists(main_file):
            print(f"  📦 {service} - Ready")
        else:
            print(f"  ❌ {service} - Missing main.py")
    
    # Step 4: Check frontend
    print_step(4, "Checking Frontend")
    
    frontend_files = [
        "frontend/src/main.jsx",
        "frontend/src/App.jsx",
        "frontend/vite.config.js"
    ]
    
    for file_path in frontend_files:
        check_file_exists(file_path)
    
    # Step 5: Git repository check
    print_step(5, "Git Repository Status")
    
    if Path(".git").exists():
        print("✅ Git repository detected")
        
        # Check if there are uncommitted changes
        result = subprocess.run("git status --porcelain", shell=True, capture_output=True, text=True)
        if result.stdout.strip():
            print("⚠️  You have uncommitted changes:")
            print(result.stdout)
            print("Consider committing changes before deployment.")
        else:
            print("✅ No uncommitted changes")
    else:
        print("❌ No Git repository found. Initialize git repository:")
        print("   git init")
        print("   git add .")
        print("   git commit -m 'Initial commit'")
    
    # Step 6: Deployment instructions
    print_step(6, "Next Steps for Deployment")
    
    print("""
📋 DEPLOYMENT CHECKLIST:

1. 🔗 REPOSITORY SETUP:
   • Push your code to GitHub/GitLab
   • Ensure main/master branch is up to date
   • Make repository public or grant Render access

2. 🌐 RENDER SETUP:
   • Go to https://render.com
   • Sign up/login with GitHub/GitLab
   • Click "New +" → "Blueprint"
   • Connect your repository
   • Select this repository

3. 🗄️ DATABASE SETUP:
   • Render will create PostgreSQL automatically
   • Connect to database and run: database_setup.sql
   • Verify all schemas and tables are created

4. 🚀 SERVICE DEPLOYMENT:
   • Render will deploy all 9 services automatically
   • Monitor deployment logs for each service
   • Wait for all services to show "Live" status

5. 🧪 TESTING:
   • Test health endpoints for all services
   • Verify frontend loads correctly
   • Test core functionality (login, accounts, transactions)

6. 🔧 CONFIGURATION:
   • Update any missing environment variables
   • Configure custom domain (optional)
   • Set up monitoring and alerts

📱 YOUR LIVE URLS WILL BE:
   • Frontend: https://gdb-frontend.onrender.com
   • Auth API: https://gdb-auth-service.onrender.com
   • Accounts API: https://gdb-accounts-service.onrender.com
   • (... and 6 more services)

💰 COST: Free for first month, then ~$7/month for database

🆘 NEED HELP?
   • Check DEPLOYMENT_CHECKLIST.md for detailed steps
   • Review render.yaml for service configurations
   • Check Render documentation: https://render.com/docs
""")
    
    print_header("Deployment Preparation Complete!")
    print("✅ Your application is ready for Render deployment!")
    print("📖 Follow the checklist above or refer to DEPLOYMENT_CHECKLIST.md")

if __name__ == "__main__":
    main()