#!/bin/bash

echo "Setting up BMW Task Environment..."

# Create virtual environment with Python 3.10
echo "Creating virtual environment..."
python -m venv venv

# Activate virtual environment (Git Bash on Windows)
echo "Activating virtual environment..."
source venv/Scripts/activate

# Verify Python version
python_version=$(python --version)
echo "Using $python_version"

# Upgrade pip
echo "Upgrading pip..."
python -m pip install --upgrade pip

# Install requirements
echo "Installing requirements..."
pip install -r requirements.txt

# Create necessary directories
echo "Creating project directories..."
python -c "from task1.config import *"

# Check if Ollama is installed
echo "Checking Ollama installation..."
if ! command -v ollama &> /dev/null
then
    echo "⚠️ Ollama is not installed. Please install it from https://ollama.ai/"
    exit 1
fi

# Pull the Mistral model
echo "Pulling Mistral model..."
ollama pull mistral

echo "✅ Setup complete!"
echo "To start the application:"
echo "1. Make sure Ollama is running (ollama serve)"
echo "2. Run: streamlit run app.py" 