# Terminal (Windows: .venv\Scripts\activate)
#   python -m venv .venv
#   source .venv/bin/activate
#   pip install langchain langchain-groq python-dotenv
# .env file:  GROQ_API_KEY=your-key-here

from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()  # reads GROQ_API_KEY from .env

# Pick a current model from console.groq.com/docs/models
llm = ChatGroq(model="qwen/qwen3.8-27b", temperature=0.3)

reply = llm.invoke([
    ("system", "You are a friend who explains everything with cricket examples for absolute beginners."),
    ("human", "Explain what an LLM is in 3 short lines."),
])
print(reply.content)