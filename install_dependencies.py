#!/usr/bin/env python3
"""
Install missing dependencies for WebSnap
"""

import subprocess
import sys
import os

def run_command(command):
    """Run a command and return success status"""
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {command}")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {command}")
        print(f"Error: {e.stderr}")
        return False

def main():
    print("🔧 Installing missing dependencies for WebSnap...")
    print("=" * 50)
    
    # Try different methods to install html5lib
    methods = [
        "python3 -m pip install html5lib==1.1",
        "python -m pip install html5lib==1.1", 
        "pip3 install html5lib==1.1",
        "pip install html5lib==1.1"
    ]
    
    success = False
    for method in methods:
        print(f"Trying: {method}")
        if run_command(method):
            success = True
            break
        print()
    
    if success:
        print("\n🎉 Dependencies installed successfully!")
        print("You can now run WebSnap without HTML parsing errors.")
    else:
        print("\n⚠️  Could not install html5lib automatically.")
        print("Please try manually:")
        print("  1. Activate your virtual environment")
        print("  2. Run: pip install html5lib==1.1")
        print("  3. Or install via conda: conda install html5lib")

if __name__ == "__main__":
    main()
