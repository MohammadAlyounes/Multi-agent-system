from langchain_core.tools import tool
from knowledge_base import load_vectorstore
from BnB_booking_service import BnBBookingService
from hotel_booking_service import hotel_db_toolkit_tools
from typing import  List, Dict


# ----------------------------------------------------------------------------
#  Define the agent tools
# ----------------------------------------------------------------------------

@tool(description="Search travel information about destination in Berlin.")
def search_travel_info(query: str) -> str:
    """Search embedded WikiVoyage content for information about Berlin."""
    store = load_vectorstore()
    docs = store.similarity_search(query, k=2)
    return "\n---\n".join(d.page_content for d in docs)



@tool(description="Check BnB room availability and price in Berlin, given the number of rooms or address information.")
def check_bnb_room_availability(num_rooms: int, address: str) -> List[Dict]:
    offers = BnBBookingService.get_room_offers(num_rooms)
    if not offers:
        return [{"error": f"No available BnBs found in Berlin {address} for {num_rooms} rooms."}]
    return offers


travel_tools = [search_travel_info]

booking_tools = hotel_db_toolkit_tools + [check_bnb_room_availability]


