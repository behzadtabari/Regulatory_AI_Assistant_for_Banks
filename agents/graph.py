from langchain.chat_models import ChatOpenAI
from rag_pipeline.retriever import get_retriever

llm = ChatOpenAI(model="gpt-4o-mini")

retriever = get_retriever()

def retrieve(state):

    query = state["question"]
    docs = retriever.get_relevant_documents(query)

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

    return {"answer": answer.content}