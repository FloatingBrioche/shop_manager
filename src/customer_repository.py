from src.models import Repository, Customer


class CustomerRepository(Repository):
    def retrieve_all(self):
        rows = self._conn.execute("SELECT * FROM customers")
        return [Customer(**row) for row in rows]