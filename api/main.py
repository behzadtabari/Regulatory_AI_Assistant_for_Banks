from fastapi import FastAPI
from agents.graph import retrieve, generate
from dotenv import load_dotenv
load_dotenv()

app = FastAPI()

@app.post("/chat")
def chat(question: str):

    state = {"question": question}

    state.update(retrieve(state))
    state.update(generate(state))

    return {
    "answer": state["answer"],
    "sources": state["sources"]
    }