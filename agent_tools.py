from langchain_core.tools import tool
from knowledge_base import load_vectorstore


# ----------------------------------------------------------------------------
#  Define the agent tools
# ----------------------------------------------------------------------------

@tool(description="Search travel information about destinations in Berlin.")
def search_travel_info(query: str) -> str:
    """Search embedded WikiVoyage content for information about destinations"""
    store = load_vectorstore()
    docs = store.similarity_search(query, k=2)
    return "\n---\n".join(d.page_content for d in docs)






Tools = [search_travel_info,]
