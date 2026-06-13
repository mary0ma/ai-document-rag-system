import os
from data_loader import DataLoader
from processor import DataProcessor
from chunker import DataChunker
from vector_store import VectorStore
from ollama_client import OllamaClient


def run_pipeline():

    print("\n🚀 Optimized RAG AI System Running...\n")

    # 1. Load data
    loader = DataLoader("data/test.xlsx")
    df = loader.load_file()
    df = loader.clean_data()

    # 2. Process data
    processor = DataProcessor(df)
    processed = processor.transform_to_text()

    # 3. Chunk data (optimized)
    chunker = DataChunker(processed, chunk_size=120)
    chunks = chunker.create_chunks()

    # 4. Vector DB (persistent)
    vector_db = VectorStore()

    # check if DB already exists
    rebuild = not os.path.exists("./chroma_db")

    if rebuild:
        print("[INFO] Building vector DB لأول مرة فقط...")
        vector_db.add_chunks(chunks)
    else:
        print("[INFO] Loading existing vector DB...")

    # 5. LLM
    llm = OllamaClient()

    print("\n🚀 System Ready. Type your question:\n")

    while True:

        question = input("You: ")

        if question.lower() == "exit":
            break

        # retrieve context (optimized)
        results = vector_db.query(question)
        context = "\n".join(results[:2])  # مهم للسرعة

        # generate answer
        answer = llm.generate(context, question)

        print("\n🤖 Answer:\n", answer)


if __name__ == "__main__":
    run_pipeline()