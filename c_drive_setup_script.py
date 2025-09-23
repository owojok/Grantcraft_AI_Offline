# quick_setup_c_drive.py - Optimized for C:\ installation
# Save this file as C:\GrantCraft_AI\quick_setup.py

import os
import sys
import subprocess
from pathlib import Path

def print_status(message):
    print(f"\n{'='*60}")
    print(f"  {message}")
    print(f"{'='*60}")

def check_location():
    """Verify we're running from C:\GrantCraft_AI"""
    current_path = Path.cwd()
    expected_path = Path("C:/GrantCraft_AI")
    
    if current_path != expected_path:
        print(f"WARNING: Running from {current_path}")
        print(f"Expected location: {expected_path}")
        print("\nTo fix this:")
        print("1. Copy this file to C:\\GrantCraft_AI\\")
        print("2. Open Command Prompt")
        print("3. Type: cd C:\\GrantCraft_AI")
        print("4. Type: python quick_setup.py")
        
        response = input("\nContinue anyway? (y/n): ").lower()
        if response != 'y':
            sys.exit(1)

def check_admin_rights():
    """Check if running with admin rights (recommended for C:\ access)"""
    try:
        # Try to write a test file to C:\
        test_file = Path("C:/temp_admin_test.txt")
        test_file.write_text("test")
        test_file.unlink()
        return True
    except PermissionError:
        print("NOTE: Not running as administrator.")
        print("If you encounter permission errors, try:")
        print("1. Right-click Command Prompt")
        print("2. Select 'Run as administrator'")
        print("3. Run this setup again")
        return False

def check_python_version():
    """Check Python version compatibility"""
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print(f"ERROR: Python 3.8+ required!")
        print(f"Current version: {version.major}.{version.minor}")
        print("Download Python 3.10 from: https://python.org/downloads/")
        sys.exit(1)
    
    print(f"Python {version.major}.{version.minor} detected - Compatible!")

def create_directory_structure():
    """Create required directories with proper error handling"""
    base_path = Path("C:/GrantCraft_AI")
    directories = ['src', 'outputs', 'models', 'data']
    
    print(f"Creating directories in: {base_path}")
    
    try:
        base_path.mkdir(exist_ok=True)
        print(f"✓ Main directory: {base_path}")
        
        for dir_name in directories:
            dir_path = base_path / dir_name
            dir_path.mkdir(exist_ok=True)
            print(f"✓ {dir_name}/ directory created")
            
    except PermissionError as e:
        print(f"PERMISSION ERROR: {e}")
        print("Try running Command Prompt as Administrator")
        sys.exit(1)

def install_dependencies():
    """Install Python packages with error handling"""
    print_status("Installing Dependencies (10-15 minutes)")
    
    packages = [
        'pip --upgrade',  # Upgrade pip first
        'gradio==3.41.2',
        'scikit-learn==1.3.0', 
        'pandas==2.0.3',
        'numpy==1.24.3',
        'spacy==3.6.1',
        'textstat==0.7.3',
        'matplotlib==3.7.2',
        'seaborn==0.12.2',
        'wordcloud==1.9.2',
        'PyPDF2==3.0.1',
        'pdfplumber==0.9.0',
        'python-docx==0.8.11',
        'reportlab==4.0.4',
        'joblib==1.3.2',
        'pillow==10.0.0'
    ]
    
    failed_packages = []
    
    for i, package in enumerate(packages, 1):
        print(f"\n[{i}/{len(packages)}] Installing {package}...")
        
        try:
            if package == 'pip --upgrade':
                cmd = [sys.executable, '-m', 'pip', 'install', '--upgrade', 'pip']
            else:
                cmd = [sys.executable, '-m', 'pip', 'install', package]
            
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
            
            if result.returncode == 0:
                print(f"  ✓ {package} installed successfully")
            else:
                print(f"  ✗ Failed to install {package}")
                failed_packages.append(package)
                
        except subprocess.TimeoutExpired:
            print(f"  ⚠ {package} installation timed out")
            failed_packages.append(package)
        except Exception as e:
            print(f"  ✗ Error installing {package}: {e}")
            failed_packages.append(package)
    
    # Download spaCy model
    print(f"\nDownloading spaCy English model...")
    try:
        cmd = [sys.executable, '-m', 'spacy', 'download', 'en_core_web_sm']
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
        
        if result.returncode == 0:
            print("  ✓ spaCy model downloaded successfully")
        else:
            print("  ⚠ spaCy model download failed - will retry on first run")
            failed_packages.append("spaCy model")
            
    except Exception as e:
        print(f"  ✗ spaCy model error: {e}")
        failed_packages.append("spaCy model")
    
    if failed_packages:
        print(f"\n⚠ {len(failed_packages)} packages had issues:")
        for pkg in failed_packages:
            print(f"  - {pkg}")
        print("\nYou can try installing these manually later.")
    
    return len(failed_packages) == 0

def create_launcher_scripts():
    """Create Windows batch file and cross-platform launcher"""
    
    # Windows batch file - optimized for C:\ paths
    batch_content = '''@echo off
title GrantCraft AI Enhanced
echo.
echo ===================================
echo   GrantCraft AI Enhanced
echo ===================================
echo.
echo Starting application...
cd /d C:\\GrantCraft_AI\\src
python enhanced_grantcraft_app.py
echo.
echo Application closed.
echo Press any key to exit...
pause >nul
'''
    
    batch_path = Path("C:/GrantCraft_AI/start_grantcraft.bat")
    batch_path.write_text(batch_content)
    print(f"✓ Created launcher: {batch_path}")
    
    # Create a simple test batch file too
    test_batch = '''@echo off
cd /d C:\\GrantCraft_AI
python test_system.py
pause
'''
    
    test_path = Path("C:/GrantCraft_AI/test_installation.bat")
    test_path.write_text(test_batch)
    print(f"✓ Created test launcher: {test_path}")

def create_test_script():
    """Create comprehensive test script"""
    
    test_content = '''# test_system.py - Verify GrantCraft AI installation
import sys
import os
from pathlib import Path

def test_python_path():
    """Test Python and path setup"""
    print("Python executable:", sys.executable)
    print("Current directory:", Path.cwd())
    print("Python path includes:")
    for p in sys.path[:3]:
        print(f"  {p}")
    print()

def test_imports():
    """Test if all required modules can be imported"""
    tests = [
        ("Gradio", lambda: __import__('gradio')),
        ("Scikit-learn", lambda: __import__('sklearn')),
        ("Pandas", lambda: __import__('pandas')),
        ("NumPy", lambda: __import__('numpy')),
        ("Matplotlib", lambda: __import__('matplotlib')),
        ("Seaborn", lambda: __import__('seaborn')),
        ("WordCloud", lambda: __import__('wordcloud')),
        ("PyPDF2", lambda: __import__('PyPDF2')),
        ("pdfplumber", lambda: __import__('pdfplumber')),
        ("python-docx", lambda: __import__('docx')),
        ("ReportLab", lambda: __import__('reportlab')),
        ("TextStat", lambda: __import__('textstat')),
        ("Joblib", lambda: __import__('joblib'))
    ]
    
    print("Testing Python Package Imports:")
    print("-" * 40)
    
    passed = 0
    for name, import_func in tests:
        try:
            import_func()
            print(f"{name:15} ✓")
            passed += 1
        except ImportError as e:
            print(f"{name:15} ✗ ({str(e)[:30]}...)")
        except Exception as e:
            print(f"{name:15} ⚠ ({str(e)[:30]}...)")
    
    print(f"\\nPackage Test Results: {passed}/{len(tests)} passed")
    return passed == len(tests)

def test_spacy_model():
    """Test spaCy model specifically"""
    print("\\nTesting spaCy Model:")
    print("-" * 20)
    try:
        import spacy
        nlp = spacy.load("en_core_web_sm")
        doc = nlp("This is a test sentence.")
        print("spaCy model ✓ (Loaded successfully)")
        return True
    except OSError:
        print("spaCy model ✗ (Model not found)")
        print("  Fix: python -m spacy download en_core_web_sm")
        return False
    except Exception as e:
        print(f"spaCy model ⚠ ({e})")
        return False

def test_file_structure():
    """Test directory structure"""
    print("\\nTesting File Structure:")
    print("-" * 25)
    
    base_path = Path("C:/GrantCraft_AI")
    required_dirs = ['src', 'outputs', 'models', 'data']
    
    if not base_path.exists():
        print(f"✗ Base directory missing: {base_path}")
        return False
    
    print(f"✓ Base directory exists: {base_path}")
    
    for dir_name in required_dirs:
        dir_path = base_path / dir_name
        if dir_path.exists():
            print(f"✓ {dir_name}/ directory exists")
        else:
            print(f"✗ {dir_name}/ directory missing")
            return False
    
    return True

def main():
    print("="*50)
    print("  GrantCraft AI Enhanced - System Test")
    print("="*50)
    
    test_python_path()
    
    packages_ok = test_imports()
    spacy_ok = test_spacy_model()
    structure_ok = test_file_structure()
    
    print("\\n" + "="*50)
    print("  FINAL RESULTS")
    print("="*50)
    
    if packages_ok and spacy_ok and structure_ok:
        print("🎉 ALL TESTS PASSED!")
        print("\\nYour GrantCraft AI installation is ready!")
        print("\\nNext steps:")
        print("1. Copy all .py code files to C:\\\\GrantCraft_AI\\\\src\\\\")
        print("2. Double-click start_grantcraft.bat to launch")
    else:
        print("⚠ SOME TESTS FAILED")
        print("\\nIssues found:")
        if not packages_ok:
            print("- Some Python packages missing")
        if not spacy_ok:
            print("- spaCy model not installed")
        if not structure_ok:
            print("- Directory structure incomplete")
        print("\\nRun quick_setup.py again to fix issues")

if __name__ == "__main__":
    main()
'''
    
    test_path = Path("C:/GrantCraft_AI/test_system.py")
    test_path.write_text(test_content)
    print(f"✓ Created test script: {test_path}")

def main():
    """Main setup function for C:\ installation"""
    print_status("GrantCraft AI Enhanced - C:\\ Drive Setup")
    
    # Check current location
    check_location()
    
    # Check admin rights (optional but recommended)
    has_admin = check_admin_rights()
    if not has_admin:
        print("Continuing without admin rights...")
    
    print("\\nThis will install GrantCraft AI Enhanced in C:\\GrantCraft_AI\\")
    print("Installation will take 10-15 minutes.")
    
    response = input("\\nContinue with installation? (y/n): ").lower().strip()
    if response != 'y':
        print("Installation cancelled.")
        return
    
    try:
        # Step 1: Check Python
        print_status("Step 1: Verifying Python Installation")
        check_python_version()
        
        # Step 2: Create directories
        print_status("Step 2: Creating Directory Structure") 
        create_directory_structure()
        
        # Step 3: Install dependencies
        print_status("Step 3: Installing Python Packages")
        success = install_dependencies()
        
        # Step 4: Create launchers and test scripts
        print_status("Step 4: Creating Launch Scripts")
        create_launcher_scripts()
        
        print_status("Step 5: Creating Test Scripts")
        create_test_script()
        
        print_status("Installation Complete!")
        
        print(f"""
🎉 GrantCraft AI Enhanced installed in C:\\GrantCraft_AI\\

NEXT STEPS:
1. Copy all 8 .py code files to: C:\\GrantCraft_AI\\src\\
2. Test installation: Double-click "test_installation.bat"
3. Launch application: Double-click "start_grantcraft.bat"

QUICK COMMANDS:
- cd C:\\GrantCraft_AI
- python test_system.py
- start_grantcraft.bat

Your installation is {"READY" if success else "MOSTLY READY"}!
{"All packages installed successfully." if success else "Some packages may need manual installation."}

Installation location: C:\\GrantCraft_AI\\
No more path space issues!
        """)
        
    except KeyboardInterrupt:
        print("\\n\\nInstallation cancelled by user.")
    except Exception as e:
        print(f"\\nInstallation failed: {e}")
        print("\\nTroubleshooting:")
        print("1. Try running Command Prompt as Administrator")
        print("2. Check your internet connection")
        print("3. Ensure Python is properly installed")

if __name__ == "__main__":
    main()
