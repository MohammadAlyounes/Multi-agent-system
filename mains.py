from langchain_community.utilities.sql_database import SQLDatabase
from langchain_openai import ChatOpenAI


hotel_db = SQLDatabase.from_uri("db/cornwall_hotels.db")  # Instantiate the SQLite database


llm = ChatOpenAI(  #  Instantiate the used LLM database
    base_url="http://localhost:1234/v1",
    api_key="no-key-needed",
    model="google/gemma-3n-e4b",  # Use Google Local LLM (Gemma).
    )


