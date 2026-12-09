from database import get_connection

try:
    con = get_connection()
    print("MySQL Connected Successfully!")

    con.close()

except Exception as e:
    print("Connection Error:", e)