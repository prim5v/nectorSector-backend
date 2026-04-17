from backend.utils.db import get_db_cursor

def get_transaction(checkout_requets_id):
    conn, cursor = get_db_cursor()
    try:
        cursor.execute("SELECT * From mpesa_sessions WHERE checkout_requets_id=%s", (checkout_requets_id,))
        return cursor.fetchone()
    finally:
        cursor.close()
        conn.close()
