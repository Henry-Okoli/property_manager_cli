import sqlite3
import pytest

from property_manager.leases import create_leases, terminate_lease
from property_manager.properties import add_property, archive_property, get_property
from property_manager.tenants import add_tenants

# create property and tenanat 
def make_property_and_tenant():
    property_id = add_property("Flat 12", "10 west groove", 5600, bedrooms=2)
    tenanat_id = add_tenants("Ada Obi")
    return property_id, tenanat_id

# shows a property is leased and occupied
def test_creating_a_lease_marks_the_property_occupied():
    property_id, tenant_id = make_property_and_tenant()

    create_leases(property_id, tenant_id, "2026-12-01", "2027-11-30")

    assert get_property(property_id)["status"] == "occupied"

# shows a terminating and available
def test_terminating_a_lease_makes_the_property_available():
    property_id, tenant_id = make_property_and_tenant()
    lease_id = create_leases(property_id, tenant_id, "2026-12-01", "2027-11-30")

    terminate_lease(lease_id)

    assert get_property(property_id)["status"] == "available"


# show archived property cannot be lease
def test_lease_on_an_archived_property_is_refused():
    property_id, tenant_id = make_property_and_tenant()
    archive_property(property_id)

    with pytest.raises(ValueError):
        create_leases(property_id, tenant_id, "2026-12-01", "2027-11-30")


# it can accept two tenant for a property.
def test_second_active_lease_on_one_property_is_refudsed():
    property_id, tenant_id = make_property_and_tenant()
    other_tenant_id = add_tenants("Sam Test")
    create_leases(property_id, tenant_id, "2026-12-01", "2027-11-30")

    with pytest.raises(sqlite3.IntegrityError):
        create_leases(property_id, other_tenant_id, "2026-12-01", "2027-11-30")
    