from pytest import fixture, mark


@mark.it("Database connects and seeds without error")
def test_connect(db_connection):
    assert True