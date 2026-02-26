from pytest import mark
from datetime import datetime

from src.models import Item, Customer, Order


@mark.it("Item() inits with expected attrs: id, name, unit_price, stock")
def test_item():
    item = Item(1, 'Cabbage', 0.22, 100)
    assert item.id == 1
    assert item.name == 'Cabbage'
    assert item.unit_price == 0.22
    assert item.stock == 100


@mark.it("Customer() inits with expected attrs: id, first_name, last_name, email")
def test_customer():
    cust = Customer(1, 'Fred', 'Eggs', 'freddie_eggs@man,hu')
    assert cust.id == 1
    assert cust.first_name == 'Fred'
    assert cust.last_name == 'Eggs'
    assert cust.email == 'freddie_eggs@man,hu'


@mark.it("Order() inits with expected attrs: id, customer_id, placed_at")
def test_order():
    order = Order(1, 1, '2048-07-08 12:00')
    assert order.id == 1
    assert order.customer_id == 1
    assert order.placed_at == datetime(2048, 7, 8, 12, 0)
