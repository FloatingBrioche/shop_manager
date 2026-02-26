from datetime import datetime

class Item:
    def __init__(self, id, name, unit_price, stock):
        self.id = id
        self.name = name
        self.unit_price = unit_price
        self.stock = stock


class Customer:
    def __init__(self, id, first_name, last_name, email):
        self.id = id
        self.first_name = first_name
        self.last_name = last_name
        self.email = email


class Order:
    def __init__(self, id, customer_id, placed_at):
        self.id = id
        self.customer_id = customer_id
        self.placed_at = datetime.fromisoformat(placed_at)
        # https://docs.python.org/3/library/datetime.html#datetime.datetime.fromisoformat