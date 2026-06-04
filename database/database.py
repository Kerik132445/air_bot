import sqlite3


def init_db():
    conn = sqlite3.connect('travel_bot.db')
    cursor = conn.cursor()

    cursor.execute("CREATE TABLE IF NOT EXISTS users (user_id INTEGER PRIMARY KEY, "
                   "role TEXT DEFAULT 'user')")

    cursor.execute(
        "CREATE TABLE IF NOT EXISTS trips ("
        "trip_id INTEGER PRIMARY KEY AUTOINCREMENT, "
        "destination TEXT NOT NULL, "
        "departure_time TEXT NOT NULL, "
        "total_seats INTEGER NOT NULL, "
        "available_seats INTEGER NOT NULL)"
    )

    cursor.execute(
        "CREATE TABLE IF NOT EXISTS tickets ("
        "ticket_id INTEGER PRIMARY KEY AUTOINCREMENT,"
        "user_id INTEGER NOT NULL,"
        "trip_id INTEGER NOT NULL)"
    )

    conn.commit()
    conn.close()


def add_trip_to_bd(destination, departure_time, total_seats):
    conn = sqlite3.connect('travel_bot.db')
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO trips (destination, departure_time, total_seats, available_seats)
        VALUES (?, ?, ?, ?)
    """, (destination, departure_time, total_seats, total_seats))

    conn.commit()
    conn.close()


def get_actual_trips():
    conn = sqlite3.connect('travel_bot.db')
    cursor = conn.cursor()

    cursor.execute(
        "SELECT trip_id, destination, departure_time, available_seats FROM trips WHERE available_seats > 0")

    trips = cursor.fetchall()
    conn.close()

    return trips


def buying_bilet(trip_id: int, user_id: int):
    conn = sqlite3.connect('travel_bot.db')
    cursor = conn.cursor()

    cursor.execute(
        "SELECT available_seats FROM trips WHERE trip_id = ?", (trip_id,))
    res = cursor.fetchone()

    if res and res[0] > 0:
        cursor.execute(
            "UPDATE trips SET available_seats = available_seats - 1 WHERE trip_id = ?", (trip_id,))

        cursor.execute(
            "INSERT INTO tickets (user_id, trip_id) VALUES (?, ?)", (user_id, trip_id)
        )
        conn.commit()
        conn.close()
        return True

    conn.close()
    return False  # Мест нет или рейс не найден


def get_user_tickets(user_id):
    conn = sqlite3.connect('travel_bot.db')
    cursor = conn.cursor()

    cursor.execute("""SELECT tickets.ticket_id, tickets.user_id, tickets.trip_id, trips.destination, trips.departure_time, trips.available_seats
    FROM tickets 
    INNER JOIN trips
    ON tickets.trip_id = trips.trip_id
    WHERE tickets.user_id = ?""", (user_id,))

    ticket = cursor.fetchall()
    conn.close()

    return ticket
