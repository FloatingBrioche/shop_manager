from datetime import datetime

# ---------------------- Base Classes


class Model:
    def __eq__(self, other):
        return self.__dict__ == other.__dict__

    def __repr__(self):
        kv_strs = [f"{k}: {v}" for k, v in self.__dict__.items()]
        joined_kv_str = ", ".join(kv_strs)
        return f"{self.__class__.__name__}({joined_kv_str})"


class Repository:
    def __init__(self, db_connection):
        self._conn = db_connection


# ---------------------- Record Models

"""
CREATE TABLE items (
    id SERIAL PRIMARY KEY,
    name text NOT NULL UNIQUE,
    unit_price numeric(10, 2) NOT NULL CHECK (unit_price > 0),
    stock int NOT NULL CHECK (stock > -1)
);
"""


class Item(Model):
    def __init__(self, id, name, unit_price, stock):
        self.id = id
        self.name = name
        self.unit_price = unit_price
        self.stock = stock


"""
CREATE TABLE customers (
    id serial PRIMARY KEY,
    first_name text NOT NULL,
    last_name text NOT NULL,
    email VARCHAR(350) UNIQUE NOT NULL CHECK(email LIKE '%@%')
);
"""


class Customer(Model):
    def __init__(self, id, first_name, last_name, email):
        self.id = id
        self.first_name = first_name
        self.last_name = last_name
        self.email = email


"""
CREATE TABLE orders (
    id SERIAL PRIMARY KEY,
    placed_at timestamp NOT NULL,
    customer_id int,
    CONSTRAINT fk_cust_id FOREIGN KEY (customer_id) 
    REFERENCES customers(id) ON DELETE SET NULL
);
"""


class Order(Model):
    def __init__(self, id, customer_id, placed_at):
        self.id = id
        self.customer_id = customer_id
        self.placed_at = datetime.fromisoformat(placed_at)
        # https://docs.python.org/3/library/datetime.html#datetime.datetime.fromisoformat


# ----------- Query Models

class BestSeller(Model):
    def __init__(self, name, units_sold, total_sales):
        self.name = name
        self.units_sold = units_sold
        self.total_sales = total_sales

class OrderSummary(Model):
    def __init__(self, id, placed_at, order_value):
        self.id = id
        self.placed_at = placed_at
        self.order_value = order_value

class TopCustomer(Model):
    def __init__(self, name, total_spent):
        self.name = name
        self.total_spent = total_spent