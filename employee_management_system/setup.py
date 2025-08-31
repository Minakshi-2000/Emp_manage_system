#!/usr/bin/env python
"""
Setup Script for Employee Management System
This script automates the setup process for the Django project.
"""

import os
import sys
import subprocess
import platform

def run_command(command, description):
    """Run a command and handle errors"""
    print(f"\n🔄 {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description} completed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error during {description.lower()}: {e}")
        if e.stdout:
            print(f"Output: {e.stdout}")
        if e.stderr:
            print(f"Error: {e.stderr}")
        return False

def check_python_version():
    """Check if Python version is compatible"""
    print("🐍 Checking Python version...")
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print(f"❌ Python 3.8+ is required. Current version: {version.major}.{version.minor}")
        return False
    print(f"✅ Python {version.major}.{version.minor}.{version.micro} is compatible")
    return True

def create_virtual_environment():
    """Create virtual environment"""
    if os.path.exists("venv"):
        print("📁 Virtual environment already exists")
        return True
    
    print("📁 Creating virtual environment...")
    if run_command("python -m venv venv", "Creating virtual environment"):
        return True
    return False

def activate_virtual_environment():
    """Activate virtual environment"""
    if platform.system() == "Windows":
        activate_script = os.path.join("venv", "Scripts", "activate")
        if os.path.exists(activate_script):
            print("✅ Virtual environment created")
            print("💡 To activate on Windows, run: venv\\Scripts\\activate")
        else:
            print("❌ Virtual environment activation script not found")
            return False
    else:
        activate_script = os.path.join("venv", "bin", "activate")
        if os.path.exists(activate_script):
            print("✅ Virtual environment created")
            print("💡 To activate on macOS/Linux, run: source venv/bin/activate")
        else:
            print("❌ Virtual environment activation script not found")
            return False
    
    return True

def install_dependencies():
    """Install Python dependencies"""
    print("\n📦 Installing dependencies...")
    
    # Check if virtual environment is activated
    if not hasattr(sys, 'real_prefix') and not (hasattr(sys, 'base_prefix') and sys.base_prefix != sys.prefix):
        print("⚠️  Virtual environment not activated. Please activate it first:")
        if platform.system() == "Windows":
            print("   venv\\Scripts\\activate")
        else:
            print("   source venv/bin/activate")
        print("   Then run this script again.")
        return False
    
    if run_command("pip install -r requirements.txt", "Installing dependencies"):
        return True
    return False

def run_migrations():
    """Run Django migrations"""
    print("\n🗄️  Setting up database...")
    
    if run_command("python manage.py makemigrations", "Creating migrations"):
        if run_command("python manage.py migrate", "Applying migrations"):
            return True
    return False

def create_superuser():
    """Create superuser account"""
    print("\n👤 Creating superuser account...")
    print("💡 You'll be prompted to enter username, email, and password")
    
    if run_command("python manage.py createsuperuser", "Creating superuser"):
        return True
    return False

def seed_sample_data():
    """Seed sample employee data"""
    print("\n🌱 Seeding sample data...")
    
    if run_command("python seed_data.py", "Seeding sample data"):
        return True
    return False

def main():
    """Main setup function"""
    print("🚀 Employee Management System - Setup")
    print("=" * 50)
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Create virtual environment
    if not create_virtual_environment():
        print("❌ Failed to create virtual environment")
        sys.exit(1)
    
    # Activate virtual environment
    if not activate_virtual_environment():
        print("❌ Failed to activate virtual environment")
        sys.exit(1)
    
    print("\n" + "="*50)
    print("📋 SETUP INSTRUCTIONS:")
    print("="*50)
    print("1. Activate the virtual environment:")
    if platform.system() == "Windows":
        print("   venv\\Scripts\\activate")
    else:
        print("   source venv/bin/activate")
    
    print("\n2. Install dependencies:")
    print("   pip install -r requirements.txt")
    
    print("\n3. Run database migrations:")
    print("   python manage.py makemigrations")
    print("   python manage.py migrate")
    
    print("\n4. Create superuser account:")
    print("   python manage.py createsuperuser")
    
    print("\n5. (Optional) Seed sample data:")
    print("   python seed_data.py")
    
    print("\n6. Run the development server:")
    print("   python manage.py runserver")
    
    print("\n7. Access the application:")
    print("   - Admin Panel: http://127.0.0.1:8000/admin/")
    print("   - Dashboard: http://127.0.0.1:8000/")
    
    print("\n" + "="*50)
    print("🎉 Setup instructions completed!")
    print("Follow the steps above to complete the installation.")
    print("="*50)

if __name__ == '__main__':
    main()


