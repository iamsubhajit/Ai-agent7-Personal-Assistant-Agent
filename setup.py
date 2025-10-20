"""
Setup script for the AI Personal Assistant Agent.
"""

import os
import sys
import subprocess

def check_python_version():
    """Check if Python version is compatible."""
    if sys.version_info < (3, 8):
        print("❌ Python 3.8 or higher is required.")
        print(f"Current version: {sys.version}")
        return False
    print(f"✅ Python version: {sys.version}")
    return True

def install_dependencies():
    """Install required dependencies."""
    print("📦 Installing dependencies...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Dependencies installed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install dependencies: {e}")
        return False

def setup_environment():
    """Set up environment variables."""
    print("🔧 Setting up environment...")
    
    if not os.path.exists(".env"):
        print("📝 Creating .env file...")
        with open(".env", "w") as f:
            f.write("# AI Personal Assistant Agent Configuration\n")
            f.write("# Get your Gemini API key from: https://makersuite.google.com/app/apikey\n")
            f.write("GEMINI_API_KEY=your_gemini_api_key_here\n")
        print("✅ .env file created!")
        print("⚠️  Please edit .env and add your Gemini API key")
    else:
        print("✅ .env file already exists")

def create_data_directory():
    """Create data directory."""
    print("📁 Creating data directory...")
    os.makedirs("data", exist_ok=True)
    print("✅ Data directory created!")

def run_tests():
    """Run basic tests."""
    print("🧪 Running tests...")
    try:
        subprocess.check_call([sys.executable, "test_assistant.py"])
        print("✅ All tests passed!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Tests failed: {e}")
        return False

def main():
    """Main setup function."""
    print("🚀 Setting up AI Personal Assistant Agent")
    print("=" * 50)
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Install dependencies
    if not install_dependencies():
        sys.exit(1)
    
    # Setup environment
    setup_environment()
    
    # Create data directory
    create_data_directory()
    
    # Run tests
    if not run_tests():
        print("⚠️  Tests failed, but setup completed. You can still use the assistant.")
    
    print("\n🎉 Setup completed successfully!")
    print("\nNext steps:")
    print("1. Edit .env file and add your Gemini API key")
    print("2. Run: python assistant.py --help")
    print("3. Try: python examples.py to see examples")
    print("\nFor help, check the README.md file")

if __name__ == "__main__":
    main()
