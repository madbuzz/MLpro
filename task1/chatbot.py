import requests
import json
import os
import sys
from typing import Optional, Dict, Any

class ChatBot:
    def __init__(self, model: str = "mistral") -> None:
        self.model = model
        self.base_url = "http://localhost:11434/api"
        self.history: list[Dict[str, str]] = []
        
        # Debug information
        print("\n=== BMW Task Assistant Debug Info ===")
        print(f"Current working directory: {os.getcwd()}")
        print(f"Python version: {sys.version}")
        print(f"Model: {self.model}")
        print(f"API URL: {self.base_url}")
        
        try:
            print("\nTesting Ollama connection...")
            response = requests.get(f"{self.base_url}/tags")
            print(f"Response status code: {response.status_code}")
            
            if response.status_code == 200:
                print("✓ Successfully connected to Ollama")
                models = response.json()
                print("\nAvailable models:")
                for model in models.get('models', []):
                    print(f"- {model['name']}")
            else:
                print(f"✗ Failed to connect to Ollama (Status: {response.status_code})")
                print("Response content:", response.text)
                sys.exit(1)
        except Exception as e:
            print(f"✗ Connection error: {str(e)}")
            print("\nTroubleshooting steps:")
            print("1. Make sure Ollama is running (ollama serve)")
            print("2. Check if port 11434 is available")
            print("3. Verify Ollama installation (ollama --version)")
            sys.exit(1)

    def generate_response(self, prompt: str) -> Optional[str]:
        print("\n[Sending request to Ollama]")
        print(f"Prompt: {prompt}")
        
        try:
            response = requests.post(
                f"{self.base_url}/generate",
                json={
                    "model": self.model,
                    "prompt": prompt,
                    "stream": False
                }
            )
            print(f"Response status: {response.status_code}")
            
            if response.status_code == 200:
                result = response.json()
                print("✓ Got response from model")
                return result["response"]
            else:
                print(f"✗ Error response: {response.text}")
                return None
        except Exception as e:
            print(f"✗ Error: {str(e)}")
            return None

    def chat(self) -> None:
        print("\n=== BMW Task Assistant ===")
        print("Commands:")
        print("- Type 'help' for available tasks")
        print("- Type 'exit' to quit")
        print("\nReady to help with BMW tasks!")

        while True:
            try:
                user_input = input("\nYou: ").strip()
                print(f"[Received input: {user_input}]")
                
                if user_input.lower() == 'exit':
                    print("\nGoodbye! Have a great day!")
                    break
                    
                if user_input.lower() == 'help':
                    print("\nI can help you with:")
                    print("1. Parts similarity analysis")
                    print("2. Binary classification")
                    print("3. Timestamp calculations")
                    print("4. Business hours calculation")
                    continue
                
                if not user_input:
                    print("Please type something!")
                    continue
                
                response = self.generate_response(user_input)
                
                if response:
                    print("\nAssistant:")
                    print(response)
                else:
                    print("\n✗ No response received. Please try again.")
                
            except KeyboardInterrupt:
                print("\nExiting...")
                break
            except Exception as e:
                print(f"\n✗ Error: {str(e)}")

if __name__ == "__main__":
    try:
        print("Starting BMW Task Assistant...")
        chatbot = ChatBot()
        chatbot.chat()
    except Exception as e:
        print(f"\n✗ Fatal error: {str(e)}") 