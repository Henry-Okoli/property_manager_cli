from property_manager import db

def test_database_starts_empty():
    connection = db.get_connection()
    count = connection.execute("SELECT COUNT (*) FROM properties").fetchone()[0]
    connection.close()
    assert count == 0

