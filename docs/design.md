# Shop Manager Design

## 1. User stories

```

As a shop manager
So I can know which items I have in stock
I want to keep a list of my shop items with their name and unit price.

As a shop manager
So I can know which items I have in stock
I want to know which quantity (a number) I have for each item.

As a shop manager
So I can manage items
I want to be able to create a new item.

As a shop manager
So I can know which orders were made
I want to keep a list of orders with their customer name.

As a shop manager
So I can know which orders were made
I want to assign each order to their corresponding item.

As a shop manager
So I can know which orders were made
I want to know on which date an order was placed. 

As a shop manager
So I can manage orders
I want to be able to create a new order.

```


## 2. Table Names and Columns



| Record                | Properties          |
| --------------------- | ------------------  |
| orders                | customer_name, placed_at
| items                 | name, unit_price, stock
| orders_items          | order_id, item_id, quantity, value


## 3. Column Data Types

[Here's a full documentation of PostgreSQL data types](https://www.postgresql.org/docs/current/datatype.html).


```
Table: orders
id: SERIAL PRIMARY KEY
customer_name: text
placed_at: timestamp

Table: items
id: SERIAL PRIMARY KEY
name: text
unit_price: numeric(10, 2)
stock: int CHECK > -1

Table: orders_items
order_id: fk refs orders(id)
item_id: fk refs items(id)
quantity: int check > 0
value: numeric(20, 2)
```


## 6. Create Table Queries

```sql

CREATE TABLE customers (
    id serial PRIMARY KEY
    first_name text NOT NULL,
    last_name text NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL
)

CREATE TABLE order (
  id SERIAL PRIMARY KEY,
  placed_at timestamp NOT NULL,
  customer_id int,
  CONSTRAINT fk_cust_id FOREIGN KEY (customer_id) 
  REFERENCES customers(id) ON DELETE SET NULL
);

-- Create the second table.
CREATE TABLE items (
  id SERIAL PRIMARY KEY,
  name text NOT NULL UNIQUE,
  unit_price numeric(10, 2) NOT NULL CHECK (unit_price > 0),
  stock int NOT NULL CHECK (stock > -1)
);

-- Create the join table.
CREATE TABLE orders_items (
  order_id int,
  item_id int,
  constraint fk_order foreign key(order_id) references posts(id) on delete cascade,
  constraint fk_item foreign key(tag_id) references tags(id) on delete cascade,
  PRIMARY KEY (order_id, item_id)
);

```
