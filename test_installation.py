#!/usr/bin/env python3
"""
Test script to verify all required packages are installed correctly.
"""

def test_imports():
    """Test that all required packages can be imported."""
    tests_passed = 0
    tests_failed = 0
    
    # Test basic Python
    print("Testing Python standard library...")
    try:
        import re
        import os
        import sys
        import json
        import csv
        print("✓ Standard library imports successful")
        tests_passed += 1
    except ImportError as e:
        print(f"✗ Standard library import failed: {e}")
        tests_failed += 1
    
    # Test web scraping
    print("\nTesting web scraping packages...")
    try:
        import requests
        print(f"✓ requests {requests.__version__}")
        tests_passed += 1
    except ImportError as e:
        print(f"✗ requests import failed: {e}")
        tests_failed += 1
    
    try:
        import bs4
        print(f"✓ beautifulsoup4 {bs4.__version__}")
        tests_passed += 1
    except ImportError as e:
        print(f"✗ beautifulsoup4 import failed: {e}")
        tests_failed += 1
    
    # Test Excel and data
    print("\nTesting Excel/CSV/JSON packages...")
    try:
        import openpyxl
        print(f"✓ openpyxl {openpyxl.__version__}")
        tests_passed += 1
    except ImportError as e:
        print(f"✗ openpyxl import failed: {e}")
        tests_failed += 1
    
    try:
        import pandas
        print(f"✓ pandas {pandas.__version__}")
        tests_passed += 1
    except ImportError as e:
        print(f"✗ pandas import failed: {e}")
        tests_failed += 1
    
    # Test PDF and Word
    print("\nTesting PDF/Word packages...")
    try:
        import PyPDF2
        print(f"✓ PyPDF2 {PyPDF2.__version__}")
        tests_passed += 1
    except ImportError as e:
        print(f"✗ PyPDF2 import failed: {e}")
        tests_failed += 1
    
    try:
        import docx
        print(f"✓ python-docx")
        tests_passed += 1
    except ImportError as e:
        print(f"✗ python-docx import failed: {e}")
        tests_failed += 1
    
    # Test image manipulation
    print("\nTesting image packages...")
    try:
        from PIL import Image
        import PIL
        print(f"✓ Pillow {PIL.__version__}")
        tests_passed += 1
    except ImportError as e:
        print(f"✗ Pillow import failed: {e}")
        tests_failed += 1
    
    # Test GUI automation
    print("\nTesting GUI automation packages...")
    try:
        import pyautogui
        print(f"✓ pyautogui {pyautogui.__version__}")
        tests_passed += 1
    except ImportError as e:
        print(f"✗ pyautogui import failed: {e}")
        tests_failed += 1
    
    # Test utilities
    print("\nTesting utility packages...")
    try:
        import dateutil
        print(f"✓ python-dateutil")
        tests_passed += 1
    except ImportError as e:
        print(f"✗ python-dateutil import failed: {e}")
        tests_failed += 1
    
    # Summary
    print("\n" + "="*50)
    print(f"RESULTS: {tests_passed} passed, {tests_failed} failed")
    print("="*50)
    
    if tests_failed == 0:
        print("\n✓ All packages installed successfully!")
        print("You're ready to start working on exercises!")
        return True
    else:
        print(f"\n✗ {tests_failed} package(s) failed to import.")
        print("Please check the error messages above.")
        return False

if __name__ == "__main__":
    success = test_imports()
    exit(0 if success else 1)


