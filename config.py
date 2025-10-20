"""
Configuration file for the AI Personal Assistant Agent.
"""

import os
import warnings
import logging
from dotenv import load_dotenv

# Suppress common warnings
warnings.filterwarnings("ignore", category=UserWarning)
warnings.filterwarnings("ignore", category=FutureWarning)
warnings.filterwarnings("ignore", category=DeprecationWarning)

# Suppress absl logging warnings
logging.getLogger('absl').setLevel(logging.ERROR)
logging.getLogger('google').setLevel(logging.ERROR)
logging.getLogger('grpc').setLevel(logging.ERROR)

# Load environment variables from .env file if it exists
load_dotenv()

# Gemini API Configuration
GEMINI_API_KEY = os.getenv('GEMINI_API_KEY', 'AIzaSyDQMTPH6kMlgJa2WnzkwiYib5qzLLC-CVs')
GEMINI_MODEL = os.getenv('GEMINI_MODEL', 'gemini-2.0-flash')

# Data Storage Configuration
DATA_DIR = os.getenv('DATA_DIR', 'data')

# Logging Configuration
LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')

# Agent Configuration
MAX_AGENT_MEMORY_SIZE = int(os.getenv('MAX_AGENT_MEMORY_SIZE', '100'))
AGENT_COMMUNICATION_TIMEOUT = int(os.getenv('AGENT_COMMUNICATION_TIMEOUT', '30'))

# AI Service Configuration
AI_REQUEST_TIMEOUT = int(os.getenv('AI_REQUEST_TIMEOUT', '60'))
AI_MAX_RETRIES = int(os.getenv('AI_MAX_RETRIES', '3'))
