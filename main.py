import asyncio
from task_3.sec_chatbot import main as rag_main
from task_4.function_agent import main as agent_main

def main():
    while True:
        print("1. Basic RAG[3]")
        print("2. Mistral Function Calling Agent[4]")
        print("3. SEC Chatbot")
        print("4. Exit")

        choice = input("\nSelect a project: ").strip()

        if choice == "1":
            print("This is task 3")
            asyncio.run(rag_main())

        elif choice == "2":
            print("This is task 4")
            asyncio.run(agent_main())

        elif choice == "3":
            print("Read README.md for task 5")

        elif choice == "4":
            print("bye")
            break

        else:
            print("Please select between 1-4 only")


if __name__ == "__main__":
    main()
