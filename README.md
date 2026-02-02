# FAQ Chatbot with RAG

A production-ready FAQ chatbot implementing Retrieval-Augmented Generation (RAG) for precise, context-aware responses. Built with Python and modern NLP techniques.

## 🚀 Key Features

- **RAG Architecture**: Combines retrieval and generation for accurate responses
- **Knowledge Boundary**: Strictly adheres to provided FAQ content
- **Modular Design**: Clean separation of concerns with well-defined components
- **Extensible**: Easy to integrate with different LLM providers
- **Test Coverage**: Comprehensive test suite for reliability

## 🛠️ Technical Stack

- **Core**: Python 3.8+
- **NLP**: OpenAI GPT-3.5-turbo, Sentence Transformers
- **Vector Store**: FAISS for efficient similarity search
- **CLI**: Rich text interface with user-friendly interactions

## ⚙️ Quick Start

1. Set up environment:
   ```bash
   git clone https://github.com/ilyanozary/faq_chatbot.git
   cd faq_chatbot
   python -m venv venv
   source venv/bin/activate  # Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

2. Configure API key:
   ```bash
   cp .env.example .env
   # Edit .env with your OpenAI API key
   ```

3. Run the chatbot:
   ```bash
   python src/cli.py
   ```

## 🧠 Implementation Highlights

- **Efficient Retrieval**: Uses FAISS for fast similarity search
- **Context Management**: Maintains conversation context for coherent responses
- **Error Handling**: Robust error handling and edge case management
- **Clean Code**: Follows Python best practices and PEP 8 guidelines

## 📂 Project Structure

```
.
├── src/
│   ├── cli.py        # Command-line interface
│   ├── rag.py        # Core RAG implementation
│   └── test_rag.py   # Test suite
├── data/
│   └── faqs.json     # Knowledge base
└── requirements.txt  # Dependencies
```

## 🤝 Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📜 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
