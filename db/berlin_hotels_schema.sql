CREATE TABLE IF NOT EXISTS hotels (
    hotel_id INTEGER PRIMARY KEY AUTOINCREMENT,
    hotel_name TEXT NOT NULL,
    address TEXT NOT NULL,
    rating REAL NOT NULL,
    description TEXT
);

CREATE TABLE IF NOT EXISTS hotel_room_offers (
    offer_id INTEGER PRIMARY KEY AUTOINCREMENT,
    hotel_id INTEGER NOT NULL,
    available_rooms INTEGER NOT NULL,
    price REAL NOT NULL,
    FOREIGN KEY (hotel_id) REFERENCES hotels(hotel_id)
);


INSERT INTO hotels (hotel_name, address, rating, description) VALUES
('Maritim proArte Hotel Berlin', 'Friedrichstraße 151 Dorotheenstraße 65, 10117 Berlin Germany', 3.9, 'City View, Centrally Located'),
('Titanic Gendarmenmarkt Berlin', 'Französische Straße 30, 10117 Berlin Germany', 4.3, 'Quiet, Luxury'),
('Garner Hotel Berlin - Mitte', 'Zimmerstr. 88, 10117 Berlin Germany', 4.4, 'Quiet, Modern');



INSERT INTO hotel_room_offers (hotel_id, available_rooms, price) VALUES
(1, 1, 118),
(1, 2, 168),
(2, 1, 214),
(2, 2, 230),
(3, 1, 135),
(3, 2, 145);


