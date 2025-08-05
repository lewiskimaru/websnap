#!/usr/bin/env python3
"""
Production runner for WebSnap with ChromeDriver pre-initialization
"""

import sys
import os
import threading
import time
import atexit

# Add the current directory to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Import the app
from app import app, SELENIUM_AVAILABLE, get_chrome_driver, cleanup_chrome_driver, start_driver_cleanup_thread

def initialize_chrome_driver():
    """Initialize ChromeDriver for better user experience"""
    if SELENIUM_AVAILABLE:
        try:
            print("🔄 Pre-initializing ChromeDriver for faster user experience...")
            driver = get_chrome_driver()
            if driver:
                print("✅ ChromeDriver pre-initialized successfully!")
                print("   First extraction request will be much faster now.")
                return True
            else:
                print("⚠️  ChromeDriver pre-initialization failed, will initialize on first request")
                return False
        except Exception as e:
            print(f"⚠️  ChromeDriver pre-initialization failed: {e}")
            print("   Will fall back to initializing on first request")
            return False
    else:
        print("ℹ️  Selenium not available, advanced rendering disabled")
        return False

def main():
    """Main function to run WebSnap in production mode"""
    print("\n" + "="*80)
    print("🚀 WebSnap - Website Extractor (Production Mode)")
    print("="*80)
    
    # Register cleanup function for app shutdown
    atexit.register(cleanup_chrome_driver)
    
    # Start background cleanup thread
    start_driver_cleanup_thread()
    
    # Pre-initialize ChromeDriver
    print("\n📋 Initializing components...")
    driver_ready = initialize_chrome_driver()
    
    if driver_ready:
        print("🎉 All components ready!")
    else:
        print("⚠️  Some components not ready, but app will still work")
    
    print("\n" + "="*80)
    print("🌐 WebSnap is running!")
    print("📍 Access it in your browser at: http://127.0.0.1:5001")
    print("🔧 Running in production mode (no auto-reload)")
    print("="*80 + "\n")
    
    try:
        # Run without debug mode for production
        app.run(host='127.0.0.1', port=5001, debug=False, threaded=True)
    except KeyboardInterrupt:
        print("\n🛑 Shutting down...")
        cleanup_chrome_driver()
        print("👋 Goodbye!")
    except Exception as e:
        print(f"❌ Error running app: {e}")
        cleanup_chrome_driver()

if __name__ == '__main__':
    main()
