import sqlite3
import requests

TIMEOUT = 5


def test_api_matches_database_record_id_4():
    api_url = "https://jsonplaceholder.typicode.com/todos/4"
    api_response = requests.get(api_url, timeout=TIMEOUT)
    assert api_response.status_code == 200
    api_data = api_response.json()

    connection = sqlite3.connect(":memory:")
    cursor = connection.cursor()

    try:
        cursor.execute("""
            CREATE TABLE system_todos (
                todo_id INTEGER PRIMARY KEY,
                title TEXT,
                status INTEGER
            )
        """)

        cursor.execute(
            "INSERT INTO system_todos VALUES (4, 'et porro tempora', 1)"
        )
        connection.commit()

        cursor.execute("SELECT title FROM system_todos WHERE todo_id = 4")
        db_data = cursor.fetchone()

        assert api_data["title"] == db_data[0]

    finally:
        connection.close()