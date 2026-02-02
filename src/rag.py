import json
import os
from typing import List, Dict, Any, Optional
from pathlib import Path

from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_text_splitters import RecursiveCharacterTextSplitter

from langchain_core.documents import Document

from langchain_openai import ChatOpenAI

from langchain.chains import RetrievalQA
from langchain.prompts import PromptTemplate

import numpy as np


class FAQRetriever:
    def __init__(self, knowledge_base_path: str):
        """
        Initialize the FAQ Retriever with the knowledge base.
        
        Args:
            knowledge_base_path: Path to the JSON file containing FAQs
        """
        self.knowledge_base_path = knowledge_base_path
        self.vector_store = None
        self.retriever = None
        self.qa_chain = None
        self.initialize_components()
    
    def load_knowledge_base(self) -> List[Dict[str, Any]]:
        """Load and parse the FAQ knowledge base."""
        with open(self.knowledge_base_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        return data.get('faqs', [])
    
    def preprocess_faqs(self) -> List[Document]:
        """Convert FAQs into Document objects for processing."""
        faqs = self.load_knowledge_base()
        documents = []
        
        for faq in faqs:
            # Create a single document for each FAQ
            content = f"Question: {faq['question']}\nAnswer: {faq['answer']}"
            metadata = {
                'source': 'faq',
                'category': faq.get('category', 'general'),
                'question': faq['question']
            }
            documents.append(Document(page_content=content, metadata=metadata))
            
            # Add variations as separate documents
            for variation in faq.get('question_variations', []):
                content = f"Question: {variation}\nAnswer: {faq['answer']}"
                metadata = {
                    'source': 'faq_variation',
                    'category': faq.get('category', 'general'),
                    'original_question': faq['question'],
                    'variation': variation
                }
                documents.append(Document(page_content=content, metadata=metadata))
        
        return documents
    
    def initialize_embeddings(self):
        """Initialize the embeddings model."""
        return HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-mpnet-base-v2",
            model_kwargs={'device': 'cpu'},
            encode_kwargs={'normalize_embeddings': True}
        )
    
    def create_vector_store(self, documents: List[Document]):
        """Create a vector store from documents."""
        if not documents:
            raise ValueError("No documents provided to create vector store")
            
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200,
            length_function=len
        )
        
        split_docs = text_splitter.split_documents(documents)
        embeddings = self.initialize_embeddings()
        
        self.vector_store = FAISS.from_documents(split_docs, embeddings)
        self.retriever = self.vector_store.as_retriever(
            search_kwargs={"k": 3}  # Retrieve top 3 most similar documents
        )
    
    def initialize_qa_chain(self):
        """Initialize the QA chain with a custom prompt."""
        prompt_template = """You are a helpful AI assistant that answers questions based on the provided context. 
        If you don't know the answer, just say that you don't know, don't try to make up an answer.
        
        Context: {context}
        
        Question: {question}
        
        Answer the question based on the context above. If the context doesn't contain relevant information, 
        respond with: "I'm sorry, but I don't have enough information to answer that question accurately."
        Answer:"""
        
        PROMPT = PromptTemplate(
            template=prompt_template, 
            input_variables=["context", "question"]
        )
        
        llm = ChatOpenAI(
            model_name="gpt-3.5-turbo",
            temperature=0.2,
            max_tokens=500
        )
        
        chain_type_kwargs = {"prompt": PROMPT}
        
        self.qa_chain = RetrievalQA.from_chain_type(
            llm=llm,
            chain_type="stuff",
            retriever=self.retriever,
            return_source_documents=True,
            chain_type_kwargs=chain_type_kwargs,
            verbose=True
        )
    
    def initialize_components(self):
        """Initialize all components of the RAG system."""
        try:
            documents = self.preprocess_faqs()
            self.create_vector_store(documents)
            self.initialize_qa_chain()
        except Exception as e:
            raise RuntimeError(f"Failed to initialize RAG components: {str(e)}")
    
    def get_answer(self, question: str) -> Dict[str, Any]:
        """
        Get an answer to a question using the RAG system.
        
        Args:
            question: The user's question
            
        Returns:
            Dict containing the answer and source documents
        """
        if not question.strip():
            return {
                'answer': 'Please provide a valid question.',
                'source_documents': []
            }
        
        try:
            result = self.qa_chain({"query": question})
            
            # Format source documents
            source_docs = []
            for doc in result.get('source_documents', []):
                source_docs.append({
                    'content': doc.page_content,
                    'metadata': doc.metadata
                })
            
            return {
                'answer': result['result'],
                'source_documents': source_docs
            }
            
        except Exception as e:
            return {
                'answer': 'An error occurred while processing your question. Please try again later.',
                'error': str(e),
                'source_documents': []
            }

# Singleton instance
faq_retriever = None

def get_faq_retriever(knowledge_base_path: str) -> FAQRetriever:
    """Get or create a singleton instance of FAQRetriever."""
    global faq_retriever
    if faq_retriever is None:
        faq_retriever = FAQRetriever(knowledge_base_path)
    return faq_retriever
