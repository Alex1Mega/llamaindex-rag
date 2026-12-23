import asyncio
from llama_index.core.agent.workflow import FunctionAgent
from llama_index.llms.ollama import Ollama

def multiply(a: int, b: int) -> int: return a * b
def add(a: int, b: int) -> int: return a + b

llm = Ollama(
    model="mistral:latest",
    temperature=0,
    request_timeout=180.0,
    context_window=8192,
    is_function_calling_model=True,
)

async def main():
    agent = FunctionAgent(
        tools=[add, multiply],
        llm=llm,
        system_prompt=(
            "You are an arithmetic assistant. "
            "You have exactly two tools: add and multiply. "
            "For arithmetic expressions, call the tools to calculate the result. "
            "For (a + b) * c, call add(a, b) first, then multiply "
            "using the numeric result returned by add and the value c. "
            "Never invent tool results or describe imaginary tool calls. "
            "Never pass strings as numeric arguments. "
            "Return the final numeric result after the tools finish."
        ), verbose=True,
    )

    print("Mistral Function Calling Agent is ready.")
    print("Type 'exit' to quit.")

    while True:
        question = input("\nYou: ").strip()
        if question.lower() == "exit":
            break
        if not question:
            continue
        try:
            response = await agent.run(user_msg=question)
            print(f"\nAgent: {response}")
        except Exception as error:
            print(f"\nError: {error}")