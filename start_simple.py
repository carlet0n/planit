#!/usr/bin/env python3
import subprocess
import sys
import time
import os
from pathlib import Path

def check_command(command):
    """Check if a command is available"""
    try:
        subprocess.run([command, "--version"], capture_output=True, check=True)
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        return False

def main():
    print("Starting Garden Planner Application...")
    print("=" * 50)
    
    # Check prerequisites
    if not check_command("npm"):
        print("Error: npm is not installed or not in PATH")
        print("Please install Node.js and npm from: https://nodejs.org/")
        return False
    
    project_root = Path(__file__).parent
    frontend_dir = project_root / "frontend"
    
    print("Installing Python dependencies...")
    try:
        subprocess.run([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"], 
                      cwd=project_root, check=True, capture_output=True, text=True)
        print("Python dependencies installed successfully")
    except subprocess.CalledProcessError as e:
        print(f"Failed to install Python dependencies: {e.stderr}")
        return False
    
    print("Installing frontend dependencies...")
    try:
        subprocess.run(["npm", "install"], cwd=frontend_dir, check=True, capture_output=True, text=True)
        print("Frontend dependencies installed successfully")
    except subprocess.CalledProcessError as e:
        print(f"Failed to install frontend dependencies: {e.stderr}")
        return False
    
    print("\nStarting servers...")
    print("Backend will start on: http://localhost:8000")
    print("Frontend will start on: http://localhost:3000")
    print("API docs available at: http://localhost:8000/docs")
    print("\nBoth servers will start in separate windows...")
    print("Close those windows to stop the servers.")
    
    # Start backend in new window
    try:
        if os.name == 'nt':  # Windows
            subprocess.Popen(['start', 'cmd', '/k', 'python', 'start_backend.py'], 
                           cwd=project_root, shell=True)
        else:  # Unix-like
            subprocess.Popen(['python', 'start_backend.py'], cwd=project_root)
        print("Backend server starting...")
    except Exception as e:
        print(f"Failed to start backend: {e}")
        return False
    
    # Wait for backend to start
    time.sleep(2)
    
    # Start frontend in new window
    try:
        if os.name == 'nt':  # Windows
            subprocess.Popen(['start', 'cmd', '/k', 'npm', 'run', 'dev'], 
                           cwd=frontend_dir, shell=True)
        else:  # Unix-like
            subprocess.Popen(['npm', 'run', 'dev'], cwd=frontend_dir)
        print("Frontend server starting...")
    except Exception as e:
        print(f"Failed to start frontend: {e}")
        return False
    
    print("\n" + "=" * 50)
    print("Garden Planner is starting!")
    print("Check the opened terminal windows for server status.")
    print("=" * 50)
    
    return True

if __name__ == "__main__":
    success = main()
    if not success:
        print("\nStartup failed. Press Enter to exit...")
        input()
        sys.exit(1)
    else:
        print("\nStartup initiated successfully!")
        input("Press Enter to close this window...")