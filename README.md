# AI Document Intelligence System (RAG Pipeline)

## Overview
This project is a Retrieval-Augmented Generation (RAG) system that processes structured data, converts it into embeddings, stores it in a vector database, and allows semantic question answering using a local LLM (Ollama).

---

## Architecture

Data → Processing → Chunking → Embeddings → Vector DB → LLM → Answer

---

## Tech Stack
- Python
- Pandas
- ChromaDB
- Sentence Transformers
- Ollama (LLaMA3)

---

## Features
- End-to-end RAG pipeline
- Semantic search using embeddings
- Local LLM integration
- Persistent vector database
- Interactive Q&A system

---

## Example Usage
Run the system:

```bash
python src/main.py