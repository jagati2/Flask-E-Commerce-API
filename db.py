import os
from contextlib import contextmanager

import mysql.connector
from dotenv import load_dotenv

load_dotenv()


@contextmanager
def get_cursor():
    connection = mysql.connector.connect(
        host=os.environ.get("DB_HOST", "localhost"),
        port=int(os.environ.get("DB_PORT", "3306")),
        user=os.environ["DB_USER"],
        password=os.environ["DB_PASSWORD"],
        database=os.environ.get("DB_NAME", "flask_ecommerce"),
        # Count matched rows, so an update that changes nothing is not a 404
        client_flags=[mysql.connector.ClientFlag.FOUND_ROWS],
    )
    cursor = connection.cursor(dictionary=True)
    try:
        yield cursor
        connection.commit()
    finally:
        cursor.close()
        connection.close()
