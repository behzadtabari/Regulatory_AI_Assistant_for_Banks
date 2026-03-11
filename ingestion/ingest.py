from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_openai import OpenAIEmbeddings
import os


DATA_PATH = "../data"

docs = []

for file in os.listdir(DATA_PATH):
    loader = PyPDFLoader(os.path.join(DATA_PATH, file))
    docs.extend(loader.load())

splitter = RecursiveCharacterTextSplitter(
    chunk_size=800,
    chunk_overlap=150
)

chunks = splitter.split_documents(docs)

embeddings = OpenAIEmbeddings()

vectordb = Chroma.from_documents(
    chunks,
    embedding=embeddings,
    persist_directory="../vectorstore"
)

vectordb.persist()

print("Vector DB created")