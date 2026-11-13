import mysql.connector


def get_connection():
    """Return a connection to the database."""
    return mysql.connector.connect(host="localhost", user="", passwd="")


def show_user(username):
    """Return the information for the specified username from the users table."""
    connection = get_connection()
    cursor = connection.cursor()
    try:
        cursor.execute("SELECT * FROM users WHERE username = %s", (username,))
        return cursor.fetchone()
    finally:
        cursor.close()
        connection.close()