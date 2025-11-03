import mysql.connector

def get_db_connection():
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="root",
        database="tourism_app"
    )
    return conn


def init_db():
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INT AUTO_INCREMENT PRIMARY KEY,
        name VARCHAR(100),
        email VARCHAR(100) UNIQUE,
        password VARCHAR(100)
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS travel_data (
        id INT AUTO_INCREMENT PRIMARY KEY,
        Zone VARCHAR(50),
        State VARCHAR(100),
        City VARCHAR(100),
        Name VARCHAR(255),
        Type VARCHAR(100),
        EstablishmentYear VARCHAR(255),
        TimeToVisit FLOAT,
        GoogleRating FLOAT,
        EntranceFee FLOAT,
        AirportRadius VARCHAR(10),
        WeeklyOff VARCHAR(50),
        Significance VARCHAR(100),
        DSLRAllowed VARCHAR(10),
        ReviewsLakhs FLOAT,
        BestTime VARCHAR(100)
    )
    """)
    conn.commit()
    conn.close()
    print("✅ Database and tables created successfully!")

if __name__ == "__main__":
    init_db()
