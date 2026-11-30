from property_manager.db import get_connection, init_db
from property_manager.leases import create_leases
from property_manager.properties import add_property
from property_manager.tenants import add_tenants

"""
Check whether the properties table in the database contains any records.

    Returns:
        bool: True if the properties table is empty,
              False if it contains one or more records.
"""
def database_is_empty():
    connection = get_connection()
    try:
        count = connection.execute ("SELECT COUNT(*) FROM properties").fetchone()[0]
    finally:
        connection.close()
    return count == 0



def seed_database():
    init_db()                   # check if the db is initialized return false if not
    if not database_is_empty():
        return False

    flat_1 = add_property("Flat 1", "12 Oak Street", 85000, bedrooms=2)
    add_property("Flat 2", "5 High Street Edinburgh", 7250, bedrooms=3)
    add_property("Flat 3", "10 Highland Street, Street", 7000, bedrooms=1)

    ada = add_tenants("Ada Obi", email="ada@gmail.com", phone="0743234523")
    add_tenants("Sam Test", email="sam@gmail.com", )

    create_leases(flat_1, ada, "2026-12-01", "2027-11-30")
    return True

