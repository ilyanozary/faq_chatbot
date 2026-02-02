import os
import json
from dotenv import load_dotenv
from rag import FAQRetriever

def test_rag():
    # Load environment variables
    load_dotenv()
    
    # Path to knowledge base
    knowledge_base_path = os.path.join(
        os.path.dirname(os.path.dirname(__file__)), 
        "data", 
        "faqs.json"
    )
    
    print("Testing FAQ RAG System")
    print("======================")
    
    # Initialize the retriever
    print("\nInitializing RAG system...")
    faq_retriever = FAQRetriever(knowledge_base_path)
    
    # Test questions
    test_questions = [
        "What services do you offer?",
        "How much does your basic AI consultation cost?",
        "What's your typical project timeline?",
        "Do you offer ongoing support after implementation?",
        "What industries do you specialize in?"
    ]
    
    print("\nRunning test questions...")
    print("-----------------------")
    
    for i, question in enumerate(test_questions, 1):
        print(f"\nTest {i}: {question}")
        print("-" * 50)
        
        # Get answer
        response = faq_retriever.get_answer(question)
        
        # Print results
        print(f"\nAnswer: {response['answer']}")
        
        # Print sources
        if response.get('source_documents'):
            print("\nSource Documents:")
            for j, doc in enumerate(response['source_documents'], 1):
                source = doc.get('metadata', {}).get('source', 'Unknown')
                content = doc.get('page_content', '')[:150] + '...' if doc.get('page_content') else 'No content'
                print(f"  {j}. [{source}] {content}")
        else:
            print("\nNo source documents found.")
        
        print("\n" + "="*80 + "\n")

if __name__ == "__main__":
    test_rag()
