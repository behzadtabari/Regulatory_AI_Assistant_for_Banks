from langchain_community.vectorstores import Chroma
from langchain_openai import OpenAIEmbeddings


def get_retriever():

    vectordb = Chroma(
        persist_directory="vectorstore",
        embedding_function=OpenAIEmbeddings()
    )

    return vectordb.as_retriever(search_kwargs={"k": 4})