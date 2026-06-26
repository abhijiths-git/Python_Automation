import sqlite3

def test_database_data_integrity():
    # 1. Connect to a temporary, clean in-memory database
    connection = sqlite3.connect(":memory:")
    cursor = connection.cursor()
    
    # 2. Create a generic data table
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
    
  
    cursor.execute("SELECT item_name, stock_count FROM inventory" )
    database_record = cursor.fetchall()  
  
    assert len(database_record) == 2
    assert database_record[0][0] == "Standard Component"
    assert database_record[0][1] == 75
    assert database_record[1][0] == 'Component2'
    assert database_record[1][1] == 80

    cursor.execute("Select * from inventory")
    for row in cursor.fetchall():
        print("\nDATABASE ROW:", row)
        

    
    # 6. Clean up the connection
    connection.close()