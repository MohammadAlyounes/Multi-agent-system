from typing import TypedDict,  List


# ----------------------------------------------------------------------------
#  Create a mock Bed & Breakfast booking tool. This tool will retrieve
#  B&B room availability from a REST service.
# ----------------------------------------------------------------------------

class BnBOffer(TypedDict):
    bnb_id: int
    bnb_name: str
    address: str
    available_rooms: int
    price_per_room: float


class BnBBookingService:
    @staticmethod
    def get_room_offers(num_rooms: int) -> List[BnBOffer]:
        # Mocked REST API response. Give a wanted number of rooms, return the avaliable offers.
        mock_bnb_offers = [
            {
                {"bnb_id": 1, "bnb_name": "Artistic flat in Berlin Mitte", "address": "Mitte / Prenzlauer Berg, in between Kollwitz-Platz and Rosa-Luxemburg Platz."
                    ,"available_rooms": 2, "price_per_room": 80.0},
                {"bnb_id": 2, "bnb_name": " A dance studio ","address": " Baerwaldstrasse 52, EG, VH , 10961, Berlin, Berlin"
                    ,"available_rooms": 1, "price_per_room": 55.0},
                {"bnb_id": 3, "bnb_name": " Numa | Medium Room near KaDeWe", "address": "  Nollendorfplatz 2, 10777, Berlin, Germany"
                    ,"available_rooms": 3, "price_per_room": 100.0},
            }
            ]
        offers = [offer for offer in mock_bnb_offers if offer["available_rooms"] == num_rooms]
        return offers

