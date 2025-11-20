from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_qdrant import QdrantVectorStore
from dotenv import load_dotenv
import os
load_dotenv()
key=os.getenv("GEMINI_KEY")
#CREATE PATH
pdf_path=Path(__file__).parent / "ayurvedic.pdf"

#load the pdf into the python program
loader=PyPDFLoader(pdf_path)
# docs=loader.load()
# print(docs)

#CHUNKING USING LANGCHAIN
textSplitter=RecursiveCharacterTextSplitter(
   chunk_size=1000,
    chunk_overlap=400,
)

chunks=textSplitter.split_documents(documents=docs)

#VECTORE EMBEEDINGS
embeding_model = GoogleGenerativeAIEmbeddings(
    model="models/text-embedding-004",        # Gemini embedding model
    google_api_key=key  # from .env
)

#VECTOR DB CONNECTION
vector_db=QdrantVectorStore.from_documents(
    documents=chunks,
    embedding=embeding_model,
    url="http://localhost:6333",
    collection_name="Ayurvedic fitness"
)
print("Indexing of documents done.....")