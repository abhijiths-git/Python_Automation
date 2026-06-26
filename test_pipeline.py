import sqlite3
import requests

def test_api_matches_database_record_id_4():
    # 1. Fetch live data for TODO 4
    api_url = "https://jsonplaceholder.typicode.com/todos/4"
    api_response = requests.get(api_url)
    assert api_response.status_code == 200
    api_data = api_response.json()
    
    # 2. Set up clean in-memory database
    connection = sqlite3.connect(":memory:")
    cursor = connection.cursor()
    cursor.execute("""
        CREATE TABLE system_todos (
            todo_id INTEGER PRIMARY KEY,
            title TEXT,
            status INTEGER
        )
    """)
    
    # 3. Insert the baseline record for ID 4
    cursor.execute("INSERT INTO system_todos VALUES (4, 'et porro tempora', 1)")
    connection.commit()
    
    # 4. Query the database for ID 4
    cursor.execute("SELECT title FROM system_todos WHERE todo_id = 4")
    db_data = cursor.fetchone() 
    
    # 5. The Pipeline Verification
    assert api_data["title"] == db_data[0]
    
    # 6. Clean up
    connection.close()