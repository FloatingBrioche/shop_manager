from pytest import fixture, mark

from src.item_repository import ItemRepository
from src.models import Item


@fixture
def item_repo(db_connection):
    return ItemRepository(db_connection)


@fixture
def plunge():
    return Item(None, 'Plunge', 2.50, 100)


class TestRetrieveAll:
    @mark.it("Returns list of Item objects")
    def test_rets_items(self, item_repo):
        output = item_repo.retrieve_all()
        assert all(isinstance(x, Item) for x in output)


class TestCreate:
    @mark.it("Adds new record to items table")
    def test_create(self, item_repo, plunge):
        items_before = item_repo.retrieve_all()
        id = item_repo.create(plunge)
        plunge.id = id
        items_after = item_repo.retrieve_all()
        assert items_before + [plunge] == items_after

    @mark.it("Returns id of newly created record")
    def test_create_id(self, item_repo, plunge):
        assert item_repo.create(plunge) == 8
