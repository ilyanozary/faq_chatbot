# FAQ Chatbot with RAG (CLI Version)

A command-line based FAQ chatbot that uses Retrieval-Augmented Generation (RAG) to provide accurate, context-aware responses based on a predefined knowledge base.

## Features

- **RAG-based Question Answering**: Generates responses based on the provided knowledge base
- **Strict Knowledge Boundary**: Only answers questions within the scope of the provided FAQs
- **Fallback Mechanism**: Gracefully handles out-of-scope questions
- **Simple CLI Interface**: Easy-to-use command-line interface
- **Scalable Knowledge Base**: Easy to update and expand the FAQ database

## Prerequisites

- Python 3.8+
- pip (Python package manager)
- OpenAI API key (for GPT-3.5-turbo)

## Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd faq_chatbot
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Set up environment variables:
   Create a `.env` file in the project root and add your OpenAI API key:
   ```
   OPENAI_API_KEY=your_openai_api_key_here
   ```

## Usage

### Interactive CLI Mode

To start the interactive CLI chatbot:

```bash
# From the project root directory
python src/cli.py
```

You'll see a prompt where you can type your questions. Type 'exit', 'quit', or 'q' to exit.

### Testing the RAG System

To run the test script that verifies the RAG system with sample questions:

```bash
python src/test_rag.py
```

## Project Structure

```
faq_chatbot/
├── data/                   # Knowledge base and data files
│   └── faqs.json           # FAQ data in JSON format
├── src/                    # Source code
│   ├── cli.py              # Command-line interface
│   ├── rag.py              # RAG implementation
│   └── test_rag.py         # Test script for the RAG system
├── .env.example            # Example environment variables
├── requirements.txt        # Python dependencies
└── README.md               # This file
```

## Knowledge Base

The FAQ knowledge base is stored in `data/faqs.json`. You can add, modify, or remove questions as needed. The format is:

```json
{
  "faqs": [
    {
      "question": "Sample question",
      "answer": "Sample answer",
      "category": "Category Name",
      "question_variations": ["Alternative phrasing 1", "Alternative phrasing 2"]
    }
  ]
}
```

## Testing

The `test_rag.py` script includes a set of test questions that verify the RAG system is working correctly. You can add your own test cases to this script.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.