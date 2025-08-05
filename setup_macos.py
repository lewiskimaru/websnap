#!/usr/bin/env python3
"""
macOS Setup Script for WebSnap
This script helps fix common ChromeDriver issues on macOS
"""

import os
import platform
import subprocess
import sys
import shutil
from pathlib import Path

def run_command(command, check=True):
    """Run a shell command and return the result"""
    try:
        result = subprocess.run(command, shell=True, capture_output=True, text=True, check=check)
        return result.returncode == 0, result.stdout, result.stderr
    except subprocess.CalledProcessError as e:
        return False, e.stdout, e.stderr

def check_chrome_installation():
    """Check if Chrome is installed"""
    chrome_paths = [
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
        "/Applications/Chromium.app/Contents/MacOS/Chromium"
    ]
    
    for path in chrome_paths:
        if os.path.exists(path):
            print(f"✅ Found Chrome at: {path}")
            return True
    
    print("❌ Chrome not found. Please install Google Chrome from https://www.google.com/chrome/")
    return False

def check_homebrew():
    """Check if Homebrew is installed"""
    success, stdout, stderr = run_command("which brew", check=False)
    if success:
        print("✅ Homebrew is installed")
        return True
    else:
        print("❌ Homebrew not found")
        return False

def install_chromedriver_homebrew():
    """Install ChromeDriver using Homebrew"""
    print("Installing ChromeDriver via Homebrew...")
    
    # Update Homebrew
    print("Updating Homebrew...")
    success, stdout, stderr = run_command("brew update", check=False)
    if not success:
        print(f"Warning: Failed to update Homebrew: {stderr}")
    
    # Install ChromeDriver
    print("Installing ChromeDriver...")
    success, stdout, stderr = run_command("brew install chromedriver", check=False)
    if success:
        print("✅ ChromeDriver installed successfully via Homebrew")
        return True
    else:
        print(f"❌ Failed to install ChromeDriver via Homebrew: {stderr}")
        return False

def fix_chromedriver_permissions():
    """Fix ChromeDriver permissions and quarantine issues"""
    print("Fixing ChromeDriver permissions...")
    
    # Find ChromeDriver
    success, stdout, stderr = run_command("which chromedriver", check=False)
    if not success:
        print("❌ ChromeDriver not found in PATH")
        return False
    
    chromedriver_path = stdout.strip()
    print(f"Found ChromeDriver at: {chromedriver_path}")
    
    # Fix permissions
    try:
        os.chmod(chromedriver_path, 0o755)
        print("✅ Fixed ChromeDriver permissions")
    except Exception as e:
        print(f"❌ Failed to fix permissions: {e}")
        return False
    
    # Remove quarantine attribute
    success, stdout, stderr = run_command(f"xattr -d com.apple.quarantine '{chromedriver_path}'", check=False)
    if success:
        print("✅ Removed quarantine attribute")
    else:
        print("ℹ️  Quarantine attribute not present or already removed")
    
    return True

def clear_webdriver_cache():
    """Clear webdriver-manager cache"""
    cache_dir = Path.home() / ".wdm"
    if cache_dir.exists():
        try:
            shutil.rmtree(cache_dir)
            print("✅ Cleared webdriver-manager cache")
        except Exception as e:
            print(f"❌ Failed to clear cache: {e}")
    else:
        print("ℹ️  No webdriver-manager cache found")

def test_selenium():
    """Test if Selenium can initialize ChromeDriver"""
    print("Testing Selenium ChromeDriver initialization...")

    try:
        from selenium import webdriver
        from selenium.webdriver.chrome.options import Options
        from selenium.webdriver.chrome.service import Service
        import tempfile

        options = Options()
        options.add_argument("--headless")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--disable-gpu")
        options.add_argument("--window-size=1920,1080")

        # Additional options for macOS DevToolsActivePort fix
        options.add_argument("--remote-debugging-port=0")
        options.add_argument("--disable-dev-tools")
        options.add_argument("--no-first-run")
        options.add_argument("--no-default-browser-check")
        options.add_argument("--disable-default-apps")
        options.add_argument("--disable-background-networking")
        options.add_argument("--disable-sync")
        options.add_argument("--disable-logging")
        options.add_argument("--disable-gpu-logging")
        options.add_argument("--silent")
        options.add_argument("--log-level=3")
        options.add_argument("--disable-software-rasterizer")

        # Use temporary user data directory
        user_data_dir = tempfile.mkdtemp(prefix="chrome_test_")
        options.add_argument(f"--user-data-dir={user_data_dir}")

        # Try to initialize
        driver = webdriver.Chrome(options=options)

        # Quick test - navigate to a simple page
        driver.get("data:text/html,<html><body><h1>Test</h1></body></html>")

        # Clean up
        driver.quit()

        # Clean up temp directory
        import shutil
        try:
            shutil.rmtree(user_data_dir)
        except:
            pass

        print("✅ Selenium ChromeDriver test successful!")
        return True

    except Exception as e:
        print(f"❌ Selenium test failed: {e}")
        return False

def main():
    """Main setup function"""
    print("🚀 WebSnap macOS Setup Script")
    print("=" * 40)
    
    # Check if we're on macOS
    if platform.system() != "Darwin":
        print("❌ This script is only for macOS")
        sys.exit(1)
    
    print(f"Running on macOS {platform.mac_ver()[0]}")
    print()
    
    # Step 1: Check Chrome installation
    print("1. Checking Chrome installation...")
    if not check_chrome_installation():
        print("Please install Chrome and run this script again.")
        sys.exit(1)
    print()
    
    # Step 2: Clear existing cache
    print("2. Clearing webdriver-manager cache...")
    clear_webdriver_cache()
    print()
    
    # Step 3: Check Homebrew and install ChromeDriver
    print("3. Setting up ChromeDriver...")
    if check_homebrew():
        if install_chromedriver_homebrew():
            fix_chromedriver_permissions()
        else:
            print("Failed to install via Homebrew, webdriver-manager will be used as fallback")
    else:
        print("Homebrew not available, webdriver-manager will be used as fallback")
    print()
    
    # Step 4: Test Selenium
    print("4. Testing Selenium setup...")
    if test_selenium():
        print("\n🎉 Setup completed successfully!")
        print("You can now use WebSnap with Selenium support.")
    else:
        print("\n⚠️  Setup completed but Selenium test failed.")
        print("WebSnap will still work but may fall back to basic extraction.")
    
    print("\n📝 If you still have issues, try:")
    print("   • Restart your terminal")
    print("   • Run: pip install --upgrade selenium webdriver-manager")
    print("   • Check that Chrome is updated to the latest version")

if __name__ == "__main__":
    main()
