from google import genai
import os
from dotenv import load_dotenv
from langchain_qdrant import QdrantVectorStore
from langchain_google_genai import GoogleGenerativeAIEmbeddings

load_dotenv()
key=os.getenv("GEMINI_KEY")
client=genai.Client(api_key=key)

#Vector Embeddings
embedding_model=GoogleGenerativeAIEmbeddings(
       model="models/text-embedding-004",        # Gemini embedding model
       google_api_key=key 
)

#NEED A CONNECTION FROM DB
vector_db=QdrantVectorStore.from_existing_collection(
     url="http://localhost:6333",
     collection_name="Ayurvedic fitness",
     embedding=embedding_model
)

def process_query(query:str):
    print("SEARCHINGS CHUNKS===",query)
    search_result=vector_db.similarity_search(query=query)
    context="\n\n\n".join([f"Page Content: {result.page_content} \n Page Number: {result.metadata['page_label']} \n File Loaction: {result.metadata['source']}"
                       for result in search_result
                       ])
    
    SYSTEM_PROMPT = f"""
    ou are a helpful AI Assistant. 
    You MUST answer using ONLY the following retrieved context from the PDF.
    Always mention the relevant page number so user can read more.

    Context:
    {context}
    """
    response=client.models.generate_content(
        model="gemini-2.5-flash",
        contents=SYSTEM_PROMPT
    )
    print("OUTPUT IS RESPONSE==>",response.text)
    return response.text