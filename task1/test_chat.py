from chatbot import ChatBot
from rich.console import Console
import sys
import time

console = Console()

def test_chat():
    console.print("[bold blue]Starting BMW Chatbot Test[/bold blue]")
    console.print("[yellow]Testing with Mistral model...[/yellow]\n")

    chatbot = ChatBot()
    
    # Test cases with BMW task-specific prompts
    test_prompts = [
        "You are a BMW task assistant. Please describe your capabilities and how you can help with the given tasks.",
        "I need help with analyzing parts similarity. How would you approach finding similar parts based on their descriptions?",
        "Can you explain how to calculate business hours between two timestamps, only counting hours between 09:00-17:00 on weekdays?",
        "How would you handle binary classification for the Type column after merging two tables?",
        "exit"
    ]

    results = []
    for prompt in test_prompts:
        console.print(f"[bold green]Test Prompt:[/bold green] {prompt}\n")
        
        if prompt.ower() == 'exit':
            console.print("[bold blue]Test completed![/bold blue]")
            break
            
        start_time = time.time()
        response = chatbot.generate_response(prompt)
        end_time = time.time()
        
        if response:
            console.print(f"[bold yellow]Response:[/bold yellow]\n{response}\n")
            results.append({
                "prompt": prompt,
                "response": response,
                "time": end_time - start_time
            })
        else:
            console.print("[red]Error: No response received[/red]\n")
        
        console.print("-" * 80 + "\n")
    
    return results

if __name__ == "__main__":
    results = test_chat() 