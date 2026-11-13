import os

import mysql.connector
from mysql.connector import Error


def getConnection():
    '''
    Return a connection object for a MySQL database.
    '''
    config = {
        "host": os.environ.get("MYSQL_HOST", "localhost"),
        "port": int(os.environ.get("MYSQL_PORT", "3306")),
        "user": os.environ.get("MYSQL_USER", "root"),
        "password": os.environ.get("MYSQL_PASSWORD", ""),
        "database": os.environ.get("MYSQL_DATABASE", "test"),
        "autocommit": False,
    }

    try:
        connection = mysql.connector.connect(**config)
    except Error as err:
        raise ConnectionError(
            "Unable to connect to the MySQL database: {}".format(err)
        ) from err

    if not connection.is_connected():
        connection.close()
        raise ConnectionError("Failed to establish a connection to the MySQL database.")

    return connection


if __name__ == "__main__":
    conn = None
    try:
        conn = getConnection()
        print("Connected to MySQL database.")
    finally:
        if conn is not None and conn.is_connected():
            conn.close()
            print("Connection closed.")