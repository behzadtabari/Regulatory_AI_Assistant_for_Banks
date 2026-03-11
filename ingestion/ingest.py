from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_openai import OpenAIEmbeddings
import os
import sys
from dotenv import load_dotenv
load_dotenv()
cwd = os.getcwd()
data = cwd + "/data"


DATA_PATH = data
VECTORSTORE_PATH = "vectorstore"


def load_documents():

    documents = []

    for file in os.listdir(DATA_PATH):

        if file.endswith(".pdf"):

            path = os.path.join(DATA_PATH, file)
            loader = PyPDFLoader(os.path.join(DATA_PATH, file))
            docs = loader.load()

            for d in docs:
                d.metadata["source"] = file

            documents.extend(docs)

    return documents


def split_documents(documents):

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    return text_splitter.split_documents(documents)


def create_vectorstore(chunks):

    vectordb = Chroma.from_documents(
        documents=chunks,
        embedding=OpenAIEmbeddings(),
        persist_directory=VECTORSTORE_PATH
    )

    vectordb.persist()


if __name__ == "__main__":

    docs = load_documents()

    chunks = split_documents(docs)

    create_vectorstore(chunks)

    print("Vectorstore created successfully!")
