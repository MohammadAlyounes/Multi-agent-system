from langchain_community.utilities.sql_database import SQLDatabase
from langchain_community.agent_toolkits import SQLDatabaseToolkit
from mains import llm

# ----------------------------------------------------------------------------
#  Create a hotel booking tool, using the hotels database.
# ----------------------------------------------------------------------------



hotel_db = SQLDatabase.from_uri("sqlite:///db/berlin_hotels.db")  # Instantiate the SQLite hotels database

hotel_db_toolkit = SQLDatabaseToolkit(db=hotel_db, llm=llm)  # Instantiate SQL Database toolkit

hotel_db_toolkit_tools = hotel_db_toolkit.get_tools()
