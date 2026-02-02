import os
import sys
from dotenv import load_dotenv
from rag import get_faq_retriever
from pathlib import Path

def clear_screen():
    """Clear the terminal screen."""
    os.system('cls' if os.name == 'nt' else 'clear')

def print_banner():
    """Print the application banner."""
    banner = """
╔══════════════════════════════════════════╗
║           FAQ Chatbot (CLI)              ║
║  Type 'exit' or 'quit' to end the chat   ║
╚══════════════════════════════════════════╝
"""
    print(banner)

def main():
    # Load environment variables
    load_dotenv()
    
    # Initialize the retriever
    try:
        knowledge_base_path = os.path.join(
            os.path.dirname(os.path.dirname(__file__)), 
            "data", 
            "faqs.json"
        )
        
        if not os.path.exists(knowledge_base_path):
            print(f"Error: Knowledge base not found at {knowledge_base_path}")
            sys.exit(1)
            
        print("Initializing FAQ Chatbot...")
        faq_retriever = get_faq_retriever(knowledge_base_path)
        
        clear_screen()
        print_banner()
        
        # Main chat loop
        while True:
            try:
                user_input = input("\nYou: ").strip()
                
                if user_input.lower() in ['exit', 'quit', 'q']:
                    print("\nGoodbye!")
                    break
                    
                if not user_input:
                    continue
                
                # Get response from RAG system
                print("\nAssistant: ", end='', flush=True)
                
                # Simulate typing effect
                response = faq_retriever.get_answer(user_input)
                
                # Print the answer
                print(response['answer'])
                
                # Show source documents if available
                if response.get('source_documents'):
                    print("\nSources:")
                    for i, doc in enumerate(response['source_documents'], 1):
                        source = doc.get('metadata', {}).get('source', 'Unknown')
                        content = doc.get('page_content', '').split('\n')[0][:100] + '...'
                        print(f"  {i}. [{source}] {content}")
                
            except KeyboardInterrupt:
                print("\n\nGoodbye!")
                break
            except Exception as e:
                print(f"\nAn error occurred: {str(e)}")
                continue
                
    except Exception as e:
        print(f"Failed to initialize the chatbot: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()
