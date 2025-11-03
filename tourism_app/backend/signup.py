from .db_connect import get_db_connection

def signup(name, email, password):
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        query = "INSERT INTO users (name, email, password) VALUES (%s, %s, %s)"
        cursor.execute(query, (name, email, password))
        conn.commit()
        print("✅ User registered successfully!")
        return True
    except Exception as e:
        print("❌ Error during signup:", e)
        return False
    finally:
        conn.close()

if __name__ == "__main__":
    signup("Test User", "test@example.com", "12345")
