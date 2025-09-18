import asyncio
from langchain_community.agent_toolkits import SQLDatabaseToolkit
from langchain_community.vectorstores import Chroma
from mains import llm, hotel_db

hotel_db_toolkit = SQLDatabaseToolkit(db=hotel_db, llm=llm)  # Instance of the SQL Database toolkit
hotel_db_toolkit_tools = hotel_db_toolkit.get_tools()  # Access the toolkit’s tools




