#!/usr/bin/env python3
"""
Simple script to run the Flask application
"""
import os
import sys
import subprocess

def install_requirements():
    """Install required packages"""
    print("Installing requirements...")
    try:
        subprocess.run([sys.executable, "-m", "pip", "install", "-r", "requirements_simple.txt"], check=True)
        print("✓ Requirements installed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ Failed to install requirements: {e}")
        return False

def compile_translations():
    """Compile translation files"""
    print("Compiling translations...")
    try:
        subprocess.run([sys.executable, "compile_translations.py"], check=True)
        print("✓ Translations compiled successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ Failed to compile translations: {e}")
        return False

def run_app():
    """Run the Flask application"""
    print("Starting Flask application...")
    try:
        from app import app
        app.run(debug=True, host='0.0.0.0', port=5000)
    except Exception as e:
        print(f"✗ Failed to start application: {e}")
        return False

if __name__ == "__main__":
    print("🚀 Starting Multilingual Code Runner App")
    print("=" * 50)
    
    # Install requirements
    if not install_requirements():
        sys.exit(1)
    
    # Run the app
    print("\n🌐 Application will be available at: http://localhost:5000")
    print("Press Ctrl+C to stop the server")
    print("=" * 50)
    
    run_app()
