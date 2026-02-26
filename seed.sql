-- Remove pre-existing tables

DROP TABLE IF EXISTS orders_items;
DROP TABLE IF EXISTS orders;
DROP TABLE IF EXISTS items;
DROP TABLE IF EXISTS customers;

-- Create required tables

CREATE TABLE customers (
    id serial PRIMARY KEY,
    first_name text NOT NULL,
    last_name text NOT NULL,
    email VARCHAR(350) UNIQUE NOT NULL CHECK(email LIKE '%@%')
);

CREATE TABLE orders (
    id SERIAL PRIMARY KEY,
    placed_at timestamp NOT NULL,
    customer_id int,
    CONSTRAINT fk_cust_id FOREIGN KEY (customer_id) 
    REFERENCES customers(id) ON DELETE SET NULL
);

CREATE TABLE items (
    id SERIAL PRIMARY KEY,
    name text NOT NULL UNIQUE,
    unit_price numeric(10, 2) NOT NULL CHECK (unit_price > 0),
    stock int NOT NULL CHECK (stock > -1)
);

CREATE TABLE orders_items (
    order_id int,
    item_id int,
    quantity int NOT NULL check(quantity > 0),
    value NUMERIC(20, 2) NOT NULL CHECK(value > 0),
    constraint fk_order foreign key(order_id) references orders(id) on delete cascade,
    constraint fk_item foreign key(item_id) references items(id) on delete cascade,
    PRIMARY KEY (order_id, item_id)
);


-- Insert test data

INSERT INTO customers
    (first_name, last_name, email)
VALUES
    ('Egg', 'Man', 'egg@man.hu'),
    ('Bread', 'Man', 'bread@man.hu'),
    ('Frank', 'Plank', 'frankie@hotmail.com'),
    ('Hank', 'Plank', 'hank@man.hu'),
    ('Ruby', 'Custard', 'plurb@gmail.com');


INSERT INTO items
    (name, unit_price, stock)
VALUES
    ('Hammer', 10.20, 400),
    ('Egg fish', 599.99, 2),
    ('Trampoline', 200.00, 4),
    ('Nail', 0.50, 5000),
    ('Sausage', 1.22, 10),
    ('Flannel', 2.50, 30),
    ('Cannonball', 200, 1);


INSERT INTO orders
    (placed_at, customer_id)
VALUES
    (TIMESTAMP '2004-10-19 10:23', 1),
    (TIMESTAMP '2025-12-12 12:12', 2),
    (TIMESTAMP '2025-12-12 12:12', 3),
    (TIMESTAMP '2025-11-11 11:11', 2);

INSERT INTO orders_items
    (order_id, item_id, quantity, value)
VALUES
    (1, 1, 2, 20.40),
    (1, 4, 10, 5.00),
    (2, 7, 1, 200),
    (2, 2, 1, 599.99),
    (3, 3, 1, 200.00),
    (3, 5, 1, 1.22),
    (4, 4, 1, 0.50),
    (4, 6, 4, 10);
