import asyncio
from pathlib import Path
from html.parser import HTMLParser
from llama_index.core import (Settings, Document, StorageContext, VectorStoreIndex, load_index_from_storage)
from llama_index.core.node_parser import SentenceSplitter
from llama_index.core.tools import QueryEngineTool
from llama_index.core.query_engine import SubQuestionQueryEngine
from llama_index.core.question_gen.llm_generators import LLMQuestionGenerator
from llama_index.core.agent.workflow import FunctionAgent
from llama_index.core.workflow import Context
from llama_index.embeddings.huggingface import HuggingFaceEmbedding
from llama_index.llms.ollama import Ollama

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data" / "UBER"
STORAGE_DIR = BASE_DIR / "storage"
YEARS = range(2019, 2023)

Settings.llm = Ollama(
    model="qwen2.5:7b",
    request_timeout=180,
    context_window=8192,
    is_function_calling_model=True,
)
Settings.embed_model = HuggingFaceEmbedding(model_name="BAAI/bge-small-en-v1.5")
Settings.node_parser = SentenceSplitter(chunk_size=512, chunk_overlap=64)

class ReportParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts = []
        self.skip = False

    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style", "noscript"):
            self.skip = True

    def handle_endtag(self, tag):
        if tag in ("script", "style", "noscript"):
            self.skip = False

    def handle_data(self, data):
        if not self.skip and data.strip():
            self.parts.append(data.strip())


def read_report(path, year):
    parser = ReportParser()
    parser.feed(path.read_text(encoding="utf-8", errors="replace"))
    text = "\n".join(parser.parts)

    if not text.strip():
        raise ValueError(f"Empty report: {path}")

    return [Document(
        text=text,
        metadata={"year": year, "file_name": path.name}
    )]


def load_indices():
    indices = {}

    for year in YEARS:
        folder = STORAGE_DIR / str(year)

        if folder.exists() and any(folder.iterdir()):
            index = load_index_from_storage(StorageContext.from_defaults(persist_dir=str(folder)))
        else:
            path = DATA_DIR / f"UBER_{year}.html"

            index = VectorStoreIndex.from_documents(read_report(path, year), show_progress=True)
            folder.mkdir(parents=True, exist_ok=True)
            index.storage_context.persist(persist_dir=str(folder))

        indices[year] = index
        print(f"Index {year} ready")

    return indices


async def main():
    indices = load_indices()

    tools = [
        QueryEngineTool.from_defaults(
            query_engine=indices[year].as_query_engine(similarity_top_k=3),
            name=f"uber_{year}",
            description=f"Search Uber's annual SEC 10-K report for {year}."
        )
        for year in YEARS
    ]

    comparison = SubQuestionQueryEngine.from_defaults(
        query_engine_tools=tools,
        question_gen=LLMQuestionGenerator.from_defaults(llm=Settings.llm),
        llm=Settings.llm,
        use_async=False
    )

    tools.append(QueryEngineTool.from_defaults(
        query_engine=comparison,
        name="compare_uber_reports",
        description="Compare Uber's annual reports from 2019 to 2022."
    ))

    agent = FunctionAgent(
        tools=tools,
        llm=Settings.llm,
        system_prompt=(
            "Analyze Uber's SEC 10-K reports from 2019 to 2022. "
            "Use the year-specific tools for individual years and the "
            "comparison tool for multiple years. Do not invent facts."
        ),
        verbose=True
    )

    context = Context(agent)
    print("\nChatbot ready, 'exit' - quit.")

    while True:
        question = input("\nYour QUESTION: ").strip()

        if question.lower() == "exit":
            break
        if not question:
            continue

        try:
            print(f"\nAgent ANSWER: {await agent.run(question, ctx=context)}")
        except Exception as error:
            print(f"\nError ERROR: {error}")


if __name__ == "__main__":
    asyncio.run(main())
