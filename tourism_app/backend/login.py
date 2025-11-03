from .db_connect import get_db_connection

def login(email, password):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    query = "SELECT * FROM users WHERE email = %s AND password = %s"
    cursor.execute(query, (email, password))
    user = cursor.fetchone()
    conn.close()

    if user:
        print(f"✅ Login successful! Welcome {user['name']}.")
        return True
    else:
        print("❌ Invalid credentials.")
        return False
