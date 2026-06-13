# AI Document Intelligence System (RAG Pipeline)

## Overview

This project is a full Retrieval-Augmented Generation (RAG) system that transforms structured data (Excel files) into an intelligent question-answering system using embeddings, vector databases, and a local Large Language Model (LLM).

The system allows users to ask natural language questions and receive context-aware answers based on their own dataset.

---

## Architecture

Excel Data  
→ Data Cleaning & Processing  
→ Text Chunking  
→ Embeddings (Sentence Transformers)  
→ Vector Database (ChromaDB)  
→ Semantic Search  
→ Local LLM (Ollama - LLaMA3)  
→ Final Answer  

---

## Features

- End-to-end RAG pipeline implementation
- Data preprocessing and cleaning using Pandas
- Text chunking for better retrieval
- Embedding generation using Sentence Transformers
- Persistent vector storage using ChromaDB
- Semantic search capability
- Local LLM integration using Ollama (LLaMA3)
- Interactive question answering system via CLI

---

## Tech Stack

- Python
- Pandas
- ChromaDB
- SentenceTransformers
- Ollama (LLaMA3)
- Requests

---

## Project Structure

AI Document Intelligence System/  
│  
├── data/                  # Input dataset  
├── chroma_db/            # Vector database storage  
├── src/  
│   ├── data_loader.py  
│   ├── processor.py  
│   ├── chunker.py  
│   ├── vector_store.py  
│   ├── ollama_client.py  
│   ├── main.py  
│  
├── requirements.txt  
├── README.md  

---

## How to Run

### Install dependencies
pip install -r requirements.txt

### Run Ollama (required for LLM)
ollama run llama3

### Run the system
python src/main.py

---

## Example Usage

Ask questions such as:
- What insights are in the dataset?
- Summarize the data
- What patterns exist in the data?

---

## What I Learned

- Building RAG systems from scratch
- Vector databases and semantic search
- Embedding-based retrieval systems
- Integration of local LLMs
- System design for AI applications

---

## Future Improvements

- Web interface using Streamlit or FastAPI
- Improved chunking strategy
- Hybrid search (keyword + semantic)
- Cloud deployment
- Multi-document support

---

## Author

This project was built as part of an AI engineering learning journey focused on real-world system design and LLM-based applications.
