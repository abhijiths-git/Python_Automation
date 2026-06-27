import sqlite3


def test_database_data_integrity():
    connection = sqlite3.connect(":memory:")
    cursor = connection.cursor()
    
    try:
        cursor.execute("""
            CREATE TABLE inventory (
                item_id INTEGER PRIMARY KEY,
                item_name TEXT,
                stock_count INTEGER
            )
        """)
        
        cursor.execute("INSERT INTO inventory VALUES (101, 'Standard Component', 75)")
        cursor.execute("INSERT INTO inventory VALUES (102, 'Component2', 80)")
        connection.commit()
        
        cursor.execute("SELECT item_name, stock_count FROM inventory")
        records = cursor.fetchall()
        
        assert len(records) == 2
        assert records[0][0] == "Standard Component"
        assert records[0][1] == 75
        assert records[1][0] == "Component2"
        assert records[1][1] == 80
        
    finally:
        connection.close()