from property_manager.properties import add_property, get_property

def test_add_property_saves_the_details():
    property_id = add_property("Flat 12", "1 Oakland street", 870.30, bedrooms=3)

    saved = get_property(property_id)

    assert saved["name"] == "Flat 12"
    assert saved["address"] == "1 Oakland street"
    assert saved["monthly_rent_pence"] == 870.30
    assert saved["status"] == "available"