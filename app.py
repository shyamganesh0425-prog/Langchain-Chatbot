
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage, AIMessage

model = ChatOllama(model="llama3.2:1b")
chat_history = []

while True:
    question = input("\n Ask your question: ")

    if question.lower() == "exit":
        break

    response = model.invoke(
        chat_history + [HumanMessage(content=question)]
    )
    chat_history.append(HumanMessage(content=question))
    chat_history.append(AIMessage(content=response.content))
    print(response.content)
