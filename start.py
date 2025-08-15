#!/usr/bin/env python3
import subprocess
import sys
import time
import os
from pathlib import Path

def run_command(command, cwd=None, shell=True):
    """Run a command and return the process"""
    print(f"Running: {command}")
    if cwd:
        print(f"Working directory: {cwd}")
    
    try:
        process = subprocess.Popen(
            command,
            shell=shell,
            cwd=cwd,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )
        return process
    except Exception as e:
        print(f"Error running command: {e}")
        return None

def main():
    print("Starting Garden Planner Application...")
    print("=" * 50)
    
    # Get project root directory
    project_root = Path(__file__).parent
    frontend_dir = project_root / "frontend"
    
    # Install Python dependencies
    print("\nInstalling Python dependencies...")
    result = subprocess.run([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"], 
                          cwd=project_root, capture_output=True, text=True)
    if result.returncode != 0:
        print(f"Failed to install Python dependencies: {result.stderr}")
        return False
    print("Python dependencies installed")
    
    # Install frontend dependencies
    print("\nInstalling frontend dependencies...")
    result = subprocess.run(["npm", "install"], cwd=frontend_dir, capture_output=True, text=True)
    if result.returncode != 0:
        print(f"Failed to install frontend dependencies: {result.stderr}")
        return False
    print("Frontend dependencies installed")
    
    # Start backend server
    print("\nStarting backend server on port 8000...")
    backend_process = run_command([sys.executable, "start_backend.py"], cwd=project_root)
    if not backend_process:
        print("Failed to start backend server")
        return False
    
    # Wait a moment for backend to start
    print("Waiting for backend to initialize...")
    time.sleep(3)
    
    # Start frontend server
    print("\nStarting frontend development server on port 3000...")
    frontend_process = run_command(["npm", "run", "dev"], cwd=frontend_dir)
    if not frontend_process:
        print("Failed to start frontend server")
        backend_process.terminate()
        return False
    
    print("\n" + "=" * 50)
    print("Garden Planner is now running!")
    print("Backend API: http://localhost:8000")
    print("Frontend App: http://localhost:3000")
    print("API Documentation: http://localhost:8000/docs")
    print("=" * 50)
    print("\nPress Ctrl+C to stop both servers")
    
    try:
        # Keep script running and monitor processes
        while True:
            # Check if processes are still running
            if backend_process.poll() is not None:
                print("Backend process stopped unexpectedly")
                break
            if frontend_process.poll() is not None:
                print("Frontend process stopped unexpectedly")
                break
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nShutting down servers...")
        backend_process.terminate()
        frontend_process.terminate()
        
        # Wait for processes to terminate
        backend_process.wait(timeout=5)
        frontend_process.wait(timeout=5)
        print("Servers stopped")
    
    return True

if __name__ == "__main__":
    success = main()
    if not success:
        input("Press Enter to exit...")
        sys.exit(1)