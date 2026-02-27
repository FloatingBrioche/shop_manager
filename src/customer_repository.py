from src.models import Repository, Customer, OrderSummary


class CustomerRepository(Repository):
    def retrieve_all(self):
        rows = self._conn.execute("SELECT * FROM customers")
        return [Customer(**row) for row in rows]
    
    def retrieve_customer_orders(self, id):
        rows = self._conn.execute(
            "SELECT o.id, placed_at, sum(value) as order_value "
            "FROM orders o "
            "JOIN orders_items oi ON o.id = oi.order_id "
            "JOIN items i ON i.id = oi.item_id "
            "WHERE o.customer_id = %s "
            "GROUP BY o.id, placed_at "
            "ORDER BY id",
            [id]
        )
        return [OrderSummary(**row) for row in rows]
