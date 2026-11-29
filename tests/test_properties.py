import sqlite3

import pytest

from property_manager.properties import (add_property, get_property, archive_property, list_properties, update_property,)

# test that a property can be added and saved
def test_add_property_saves_the_details():
    property_id = add_property("Flat 12", "1 Oakland street", 870.30, bedrooms=3)

    saved = get_property(property_id)

    assert saved["name"] == "Flat 12"
    assert saved["address"] == "1 Oakland street"
    assert saved["monthly_rent_pence"] == 870.30
    assert saved["status"] == "available"

# test that a property cannot appear twice (unique)
def test_duplicate_property_name_is_refused():
    add_property("Flat 12", "Oakland street", 870.30)

    with pytest.raises(sqlite3.IntegrityError):
        add_property("Flat 12", "5 High street", 7000)

# archived properties cannot be in this list of propertis
def test_archived_property_is_hidden_from_list_but_kept():
    property_id = add_property("Flat 12", "Oakland street", 87030)

    archive_property(property_id)

    assert list_properties() == []
    assert get_property(property_id) is not None

# only update changes that are specified
def test_update_chages_only_the_fields_given():
    property_id = add_property("Flat 12", "12 Oak Street", 85000)

    update_property(property_id, rent_pence=9000)

    saved = get_property(property_id)
    assert saved["monthly_rent_pence"] == 9000
    assert saved["address"] == "12 Oak Street"
