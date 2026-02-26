from src.models import Repository, Item



class ItemRepository(Repository):
    def create(self, item: Item):
        row = self._connection.execute(
            "INSERT INTO items " \
            "  (name, unit_price, stock) " \
            "VALUES " \
            "  (%s, %s, %s) " \
            "RETURNING id",
            [item.name, item.unit_price, item.stock]
        )
        return row[0]['id']
    

    def retrieve_all(self):
        rows = self._connection.execute(
            "SELECT * FROM items"
        )
        return [Item(**row) for row in rows]