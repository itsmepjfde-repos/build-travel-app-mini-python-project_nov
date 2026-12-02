USE `Travelapp_NovMorning`;

CREATE TABLE customers (
    customer_id VARCHAR(16) NOT NULL,
    name VARCHAR(255) NOT NULL,
    email VARCHAR(320) NOT NULL,
    PRIMARY KEY (customer_id),
    UNIQUE KEY uq_customers_email (email)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE flights (
    flight_id VARCHAR(16) NOT NULL,
    airline VARCHAR(100) NOT NULL,
    source VARCHAR(100) NOT NULL,
    destination VARCHAR(100) NOT NULL,
    departure DATETIME NOT NULL,
    price DECIMAL(10, 2) NOT NULL,
    available_seats INT UNSIGNED NOT NULL,
    PRIMARY KEY (flight_id),
    KEY ix_flights_route_departure (source, destination, departure)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE hotels (
    hotel_id VARCHAR(16) NOT NULL,
    name VARCHAR(255) NOT NULL,
    city VARCHAR(100) NOT NULL,
    nightly_rate DECIMAL(10, 2) NOT NULL,
    rooms_available INT UNSIGNED NOT NULL,
    PRIMARY KEY (hotel_id),
    KEY ix_hotels_city (city)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE bookings (
    booking_id VARCHAR(16) NOT NULL,
    customer_id VARCHAR(16) NOT NULL,
    booking_type ENUM('flight', 'hotel') NOT NULL,
    item_id VARCHAR(16) NOT NULL,
    amount DECIMAL(10, 2) NOT NULL,
    status ENUM('pending', 'paid') NOT NULL,
    PRIMARY KEY (booking_id),
    KEY ix_bookings_item (booking_type, item_id),
    CONSTRAINT fk_bookings_customer
        FOREIGN KEY (customer_id) REFERENCES customers (customer_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

INSERT INTO customers (customer_id, name, email) VALUES
    ('C001', 'Ananya Rao', 'ananya.rao@example.com'),
    ('C002', 'Rohan Mehta', 'rohan.mehta@example.com'),
    ('C003', 'Meera Iyer', 'meera.iyer@example.com'),
    ('C004', 'Arjun Nair', 'arjun.nair@example.com'),
    ('C005', 'Sara Khan', 'sara.khan@example.com'),
    ('C006', 'Vikram Das', 'vikram.das@example.com'),
    ('C007', 'Neha Shah', 'neha.shah@example.com'),
    ('C008', 'Kabir Sen', 'kabir.sen@example.com'),
    ('C009', 'Diya Patel', 'diya.patel@example.com'),
    ('C010', 'Ishaan Roy', 'ishaan.roy@example.com'),
    ('C011', 'Tara Menon', 'tara.menon@example.com'),
    ('C012', 'Aarav Joshi', 'aarav.joshi@example.com'),
    ('C013', 'name1', 'name1@gmail.com');

INSERT INTO flights
    (flight_id, airline, source, destination, departure, price, available_seats)
VALUES
    ('FL101', 'SkyWays', 'Chennai', 'Mumbai', '2026-12-05 08:00:00', 4500.00, 24),
    ('FL102', 'Air India', 'Chennai', 'Mumbai', '2026-12-05 14:30:00', 5200.00, 18),
    ('FL103', 'IndiGo', 'Mumbai', 'Chennai', '2026-12-06 09:15:00', 4700.00, 21),
    ('FL104', 'SkyWays', 'Bengaluru', 'Delhi', '2026-12-07 07:45:00', 6100.00, 16),
    ('FL105', 'Air India', 'Delhi', 'Bengaluru', '2026-12-08 16:20:00', 6400.00, 12),
    ('FL106', 'IndiGo', 'Hyderabad', 'Kolkata', '2026-12-09 11:00:00', 5800.00, 20),
    ('FL107', 'SkyWays', 'Kolkata', 'Hyderabad', '2026-12-10 13:10:00', 5900.00, 17),
    ('FL108', 'Air India', 'Pune', 'Goa', '2026-12-11 10:25:00', 3900.00, 14),
    ('FL109', 'IndiGo', 'Goa', 'Pune', '2026-12-12 18:40:00', 4100.00, 19),
    ('FL110', 'SkyWays', 'Jaipur', 'Delhi', '2026-12-13 06:50:00', 3200.00, 25),
    ('FL111', 'Air India', 'Delhi', 'Jaipur', '2026-12-14 20:05:00', 3400.00, 22),
    ('FL112', 'IndiGo', 'Chennai', 'Bengaluru', '2026-12-15 12:00:00', 2800.00, 30);

INSERT INTO hotels (hotel_id, name, city, nightly_rate, rooms_available) VALUES
    ('HT201', 'Marina Comfort Inn', 'Chennai', 3200.00, 8),
    ('HT202', 'Harbour View Hotel', 'Mumbai', 5400.00, 5),
    ('HT203', 'Garden City Stay', 'Bengaluru', 4100.00, 7),
    ('HT204', 'Capital Residency', 'Delhi', 4800.00, 6),
    ('HT205', 'Pearl City Suites', 'Hyderabad', 3600.00, 9),
    ('HT206', 'Howrah Riverside Hotel', 'Kolkata', 3900.00, 3),
    ('HT207', 'Old Town Guesthouse', 'Pune', 2800.00, 10),
    ('HT208', 'Beachside Retreat', 'Goa', 6200.00, 3),
    ('HT209', 'Pink City Hotel', 'Jaipur', 3500.00, 8),
    ('HT210', 'Lakefront Rooms', 'Udaipur', 4300.00, 5),
    ('HT211', 'Hilltop Lodge', 'Shimla', 5100.00, 4),
    ('HT212', 'Temple View Stay', 'Madurai', 2600.00, 11);

INSERT INTO bookings
    (booking_id, customer_id, booking_type, item_id, amount, status)
VALUES
    ('B001', 'C001', 'flight', 'FL101', 4500.00, 'paid'),
    ('B002', 'C002', 'hotel', 'HT202', 5400.00, 'pending'),
    ('B003', 'C003', 'flight', 'FL104', 6100.00, 'pending'),
    ('B004', 'C004', 'hotel', 'HT203', 4100.00, 'paid'),
    ('B005', 'C005', 'flight', 'FL106', 5800.00, 'pending'),
    ('B006', 'C006', 'hotel', 'HT208', 6200.00, 'pending'),
    ('B007', 'C007', 'flight', 'FL108', 3900.00, 'paid'),
    ('B008', 'C008', 'hotel', 'HT209', 3500.00, 'pending'),
    ('B009', 'C009', 'flight', 'FL110', 3200.00, 'pending'),
    ('B010', 'C010', 'hotel', 'HT201', 3200.00, 'paid'),
    ('B011', 'C011', 'flight', 'FL112', 2800.00, 'pending'),
    ('B012', 'C012', 'hotel', 'HT212', 2600.00, 'pending'),
    ('B013', 'C004', 'hotel', 'HT206', 3900.00, 'pending');
