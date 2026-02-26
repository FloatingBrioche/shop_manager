from pytest import fixture, mark, raises
from decimal import Decimal

from src.item_repository import ItemRepository, NoSuchItem
from src.models import Item


@fixture
def item_repo(db_connection):
    return ItemRepository(db_connection)


@fixture
def plunge():
    return Item(None, 'Plunge', 2.50, 100)

@fixture
def new_hammer():
    return Item(1, "Hammer", 10.30, 450)


class TestRetrieveAll:
    @mark.it("Returns list of Item objects")
    def test_rets_items(self, item_repo):
        output = item_repo.retrieve_all()
        assert all(isinstance(x, Item) for x in output)

    @mark.it("Returns Item object for every record in table")
    def test_all_recs(self, item_repo):
        output = item_repo.retrieve_all()
        assert len(output) == 7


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


class TestUpdate:
    @mark.it("Updates relevant record using passed item attrs")
    def test_update(self, item_repo, new_hammer):
        hammer_before = item_repo.retrieve_by_id(1)
        item_repo.update(new_hammer)
        hammer_after = item_repo.retrieve_by_id(1)
        assert hammer_after != hammer_before
        assert hammer_after.unit_price == Decimal('10.30')
        assert hammer_after.stock == 450

    @mark.it("Raises NoSuchItem exeception if no record of passed id")
    def test_no_record(self, item_repo, new_hammer):
        with raises(NoSuchItem, match="There is no item with an id of 22"):
            new_hammer.id = 22
            item_repo.update(new_hammer)