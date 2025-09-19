from langchain_community.utilities.sql_database import SQLDatabase
from langchain_openai import ChatOpenAI
from langchain_community.embeddings import SentenceTransformerEmbeddings



llm = ChatOpenAI(  #  Instantiate the LLM
    base_url="http://localhost:1234/v1",
    api_key="no-key-needed",
    model="google/gemma-3n-e4b",  # Use Google Local LLM (Gemma).
    )

embeddings = SentenceTransformerEmbeddings(model_name='BAAI/bge-base-en-v1.5')  # Instantiate the embedding model (Local)


