import mysql.connector

def getConnection():
    '''
    Return a connection object for a MySQL database.
    '''
    config = {
        'user': 'your_username',
        'password': 'your_password',
        'host': '127.0.0.1',
        'database': 'your_database',
        'raise_on_warnings': True
    }
    return mysql.connector.connect(**config)