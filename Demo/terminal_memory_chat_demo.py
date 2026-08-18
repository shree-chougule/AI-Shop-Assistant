# memory_chat.py
# Block 10 — Version 2: memory that builds ITSELF (nothing hardcoded).
# A real chat loop: after every turn we append the new question + answer.
# Run:  python memory_chat.py   (type 'quit' to stop)
import os
from langchain_groq import ChatGroq  # 1. FIXED IMPORT: Switched from OpenAI to Groq
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.messages import HumanMessage, AIMessage
from dotenv import load_dotenv

load_dotenv()

# 2. FIXED MODEL INITIALIZATION: Using a valid Groq model string
model = ChatGroq(
    model="llama-3.3-70b-versatile",
    api_key=os.getenv("GROQ_API_KEY")
)

prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a friendly assistant. Use the conversation history to stay consistent."),
    MessagesPlaceholder("history"),
    ("human", "{question}"),
])
chain = prompt | model

history = []                                 # ① starts EMPTY — nothing hardcoded

print("Chat with the bot (type 'quit' to exit).")
while True:                                     # ② one loop = one chat turn
    question = input("You: ")
    if question.strip().lower() in {"quit", "exit"}:
        break

    # ③ send history so far
    answer = chain.invoke({"history": history, "question": question}).content   
    print("Bot:", answer)

    history.append(HumanMessage(content=question))      # ④ remember what you said...
    history.append(AIMessage(content=answer))           # ⑤ ...and what it replied
    print(f"   (history now has {len(history)} messages)")
