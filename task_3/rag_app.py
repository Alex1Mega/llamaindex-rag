from pathlib import Path
from llama_index.core import (Settings, SimpleDirectoryReader, VectorStoreIndex)
from llama_index.embeddings.huggingface import HuggingFaceEmbedding
from llama_index.llms.ollama import Ollama
from llama_index.core.node_parser import SentenceSplitter

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"

Settings.llm = Ollama(
    model="qwen2.5:7b",
    request_timeout=180.0,
    context_window=8192,
)
Settings.embed_model = HuggingFaceEmbedding(model_name="BAAI/bge-small-en-v1.5")
Settings.node_parser = SentenceSplitter(chunk_size=512, chunk_overlap=50)

def main():
    documents = SimpleDirectoryReader(input_dir=str(DATA_DIR)).load_data()

    if not documents:
        print("No documents found")
        return

    print(f"Loaded {len(documents)} document(s)")
    index = VectorStoreIndex.from_documents(documents, show_progress=True)
    query_engine = index.as_query_engine(similarity_top_k=3)
    print("\nRAG is ready, 'exit' - quit")

    while True:
        question = input("\nYour question: ").strip()

        if question.lower() == "exit":
            break

        if not question:
            continue

        response = query_engine.query(question)
        print(f"\nAnswer:\n{response}")
        print("==========ANSER ENDS HERE===========")
        print("\nRetrieved sources:")
        for i, source in enumerate(response.source_nodes, start=1):
            print(f"\nSource {i}:")
            print(source.node.get_content()[:500])

if __name__ == "__main__":
    main()
