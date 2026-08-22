"""
Trade Chatbot - Backend Application

This module sets up a Flask-based API for a trading chatbot
with context engineering and Alpha Vantage integration.
"""

from flask import Flask
from flask_cors import CORS
from dotenv import load_dotenv
import os
import sys
from pathlib import Path
import logging
import secrets

# Set up logging to capture all errors
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

# Add the project root directory to the Python path to allow absolute imports
project_root = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(project_root))

# Load environment variables from root .env file
load_dotenv(project_root / ".env")

def create_app():
    app = Flask(__name__)
    
    # Enable CORS for cross-origin requests
    CORS(app)
    
    # Configuration
    # Use an ephemeral high-entropy key for local development instead of a known
    # default. Production/multi-process deployments must set the same SECRET_KEY.
    app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY') or secrets.token_hex(32)
    app.config['ALPHA_VANTAGE_API_KEY'] = os.environ.get(
        'ALPHA_VANTAGE_API_KEY', 
        'YOUR_ALPHA_VANTAGE_API_KEY'  # Default key from MCP server
    )
    
    # Register blueprints - use absolute imports to avoid relative import issues
    from trade_chatbot.backend.api.chat import chat_bp
    from trade_chatbot.backend.api.data import data_bp
    from trade_chatbot.backend.api.mcp import mcp_bp
    from trade_chatbot.backend.api.mcp_wrapper import mcp_wrapper_bp
    from trade_chatbot.backend.api.binance_mcp import binance_mcp_bp
    
    app.register_blueprint(chat_bp, url_prefix='/api')
    app.register_blueprint(data_bp, url_prefix='/api')
    app.register_blueprint(mcp_bp, url_prefix='/api/mcp')
    app.register_blueprint(mcp_wrapper_bp, url_prefix='/api/mcp_wrapper')  # This will be our new MCP-compatible endpoint
    app.register_blueprint(binance_mcp_bp, url_prefix='/api/binance-mcp')
    
    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True, host='0.0.0.0', port=5001)
