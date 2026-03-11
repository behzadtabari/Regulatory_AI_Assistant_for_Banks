from langchain_openai import ChatOpenAI
from rag_pipeline.retriever import get_retriever
import os

llm = ChatOpenAI(model="gpt-4o-mini")

retriever = get_retriever()

def retrieve(state):

    query = state["question"]
    docs = retriever.invoke(query)
    return {"docs": docs}

def generate(state):

    context = "\n\n".join([d.page_content for d in state["docs"]])

    prompt = f"""
    Answer the question using the context.
    Always cite the sources.

    Context:
    {context}

    Question:
    {state["question"]}
    """

    answer = llm.invoke(prompt)
    sources = []

    for d in state["docs"]:
        src = d.metadata.get("source", "unknown")
        page = d.metadata.get("page", "unknown")

        sources.append(f"{src} — page {page}")

    return {
    "answer": answer.content,
    "sources": list(set(sources))
        }