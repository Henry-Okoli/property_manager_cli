from property_manager.properties import list_properties
from property_manager.seed import seed_database

def test_seed_add_the_sample_properties():
    assert seed_database() is True
    assert len(list_properties()) == 3


def test_seed_does_nothing_when_data_already_exist():
    seed_database()

    assert seed_database() is False
    assert len(list_properties()) == 3