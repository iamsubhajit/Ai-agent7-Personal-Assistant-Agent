"""
Setup script for configuring the Gemini API key.
"""

import os
import sys

def setup_api_key():
    """Setup the Gemini API key."""
    print("Setting up Gemini API Configuration")
    print("=" * 50)
    
    # Check if config.py exists
    if os.path.exists('config.py'):
        print("Configuration file found")
        
        # Read current config
        with open('config.py', 'r') as f:
            content = f.read()
        
        # Check if API key is already set
        if 'AIzaSyDQMTPH6kMlgJa2WnzkwiYib5qzLLC-CVs' in content:
            print("API key is already configured")
            print("Model: gemini-2.0-flash")
            return True
        else:
            print("API key not found in config.py")
    else:
        print("Configuration file not found")
        return False
    
    return True

def test_api_connection():
    """Test the API connection."""
    print("\nTesting API Connection")
    print("=" * 30)
    
    try:
        from ai_service import AIService
        
        # Initialize AI service
        ai_service = AIService()
        print(f"AI Service initialized successfully")
        print(f"Model: {ai_service.model_name}")
        
        # Test with a simple request
        test_prompt = "Hello, this is a test. Please respond with 'API connection successful'."
        
        print("Testing API connection...")
        response = ai_service.model.generate_content(test_prompt)
        
        print(f"API Response: {response.text}")
        print("API connection test successful!")
        
        return True
        
    except Exception as e:
        print(f"API connection test failed: {e}")
        return False

def main():
    """Main setup function."""
    print("Gemini API Setup for AI Personal Assistant")
    print("=" * 60)
    
    # Setup API key
    if setup_api_key():
        print("\nConfiguration setup completed")
    else:
        print("\nConfiguration setup failed")
        sys.exit(1)
    
    # Test API connection
    if test_api_connection():
        print("\nSetup completed successfully!")
        print("\nYou can now use the AI features:")
        print("python multi_agent_assistant.py --help")
    else:
        print("\nSetup completed but API test failed")
        print("The system will work with fallback methods")
        print("Check your API key and internet connection")

if __name__ == "__main__":
    main()
