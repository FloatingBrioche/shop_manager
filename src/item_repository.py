from src.models import Repository, Item, BestSeller


class NoSuchItem(Exception):
    pass


class ItemRepository(Repository):
    def create(self, item: Item):
        row = self._conn.execute(
            "INSERT INTO items "
            "  (name, unit_price, stock) "
            "VALUES "
            "  (%s, %s, %s) "
            "RETURNING id",
            [item.name, item.unit_price, item.stock],
        )
        return row[0]["id"]

    def retrieve_all(self):
        rows = self._conn.execute("SELECT * FROM items")
        return [Item(**row) for row in rows]

    def retrieve_by_id(self, id):
        rows = self._conn.execute("SELECT * FROM items WHERE id = %s", [id])
        if rows:
            return Item(**rows[0])

    def retrieve_best_sellers(self):
        rows = self._conn.execute(
            "SELECT name, sum(quantity) as units_sold, sum(value) as total_sales "
            "FROM items i "
            "JOIN orders_items oi ON i.id = oi.item_id "
            "GROUP BY id, name "
            "ORDER BY units_sold DESC, total_sales DESC"
        )
        return [BestSeller(**row) for row in rows]

    def update(self, item: Item):
        rows = self._conn.execute(
            "UPDATE items "
            "SET name = %s, "
            "unit_price = %s, "
            "stock = %s "
            "WHERE id = %s "
            "RETURNING *",
            [item.name, item.unit_price, item.stock, item.id],
        )
        if not rows:
            raise NoSuchItem(f"There is no item with an id of {item.id}")

    def delete(self, id):
        rows = self._conn.execute("DELETE FROM items WHERE id = %s RETURNING *", [id])

        if not rows:
            raise NoSuchItem(f"There is no item with an id of {id}")
