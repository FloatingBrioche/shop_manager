import sys


from rich.console import Console
from rich.table import Table
from rich.prompt import Prompt, FloatPrompt, IntPrompt
from rich import box
from rich.columns import Columns

from src.db_connection import DatabaseConnection
from src.item_repository import ItemRepository
from src.customer_repository import CustomerRepository
from src.models import Item


class ShopManager:
    def __init__(self):
        self._connection = DatabaseConnection()
        self._io = Console()
        self._connection.connect()
        self._connection.seed()
        self._actions = {
            "1": self._see_inventory,
            "2": self._add_inventory,
            "3": self._see_best_sellers,
            "4": self._see_customers,
            "5": self._see_customers_orders,
            "6": self._see_my_top_customers,
            "7": 'Create a new order',
            "8": "See items sold by month",
            "9": "See takings per month",
            "10": sys.exit,
        }
        self._repos = {
            "customer": CustomerRepository(self._connection),
            "item": ItemRepository(self._connection),
        }

    def run(self):
        self._io.clear()
        self._io.print()
        self._io.rule("[bold blue]Welcome to Shop Manager!")

        while True:
            self._show_options()
            self._io.print()
            choice = Prompt.ask(
                "What would you like to do next?",
                console=self._io,
                choices=("1", "2", "3", "4", "5", "6", "7", "8", "9", "10"),
            )
            self._actions[choice]()

    def _show_options(self):
        self._io.print(
            "\nShop Manager can help you with many different tasks. "
            "Here are your options:\n"
        )
        options = (
            "1: See my inventory",
            "2: Add inventory",
            "3: See best-sellers",
            "4: See my customers",
            "5: See a customer's orders",
            "6: See my top customers",
            "7: Create a new order",
            "8: See items sold by month",
            "9: See takings per month",
            "10: Exit Shop Manager",
        )

        columns = Columns(options, equal=True, expand=True)
        self._io.print(columns)

    def _see_inventory(self):
        inventory = self._repos["item"].retrieve_all()
        self._print_objects_as_table(inventory)

    def _add_inventory(self):
        name = Prompt.ask(
                "What is the name of the item you'd like to add?",
                console=self._io
            )
        unit_price = FloatPrompt.ask(
                "What is the unit price of the item you'd like to add?",
                console=self._io
            )
        stock = IntPrompt.ask(
                "How many units of the item would you like to add?",
                console=self._io
            )
        new_item = Item(None, name, unit_price, stock)
        self._repos['item'].create(new_item)

    def _see_best_sellers(self):
        best_sellers = self._repos['item'].retrieve_best_sellers()
        self._print_objects_as_table(best_sellers)

    def _see_customers(self):
        customers = self._repos["customer"].retrieve_all()
        self._print_objects_as_table(customers)

    def _see_customers_orders(self):
        id = IntPrompt.ask(
                "What is the id of the customer whose orders you'd like to see?",
                console=self._io
            )
        customers_orders = self._repos['customer'].retrieve_customer_orders(id)
        self._print_objects_as_table(customers_orders)
    
    def _see_my_top_customers(self):
        top_customers = self._repos['customer'].retrieve_top_customers()
        self._print_objects_as_table(top_customers)
        
    def _print_objects_as_table(self, objects: list):
        obj_name = objects[0].__class__.__name__
        cols = list(objects[0].__dict__.keys())
        rows = [list(str(val) for val in obj.__dict__.values()) for obj in objects]

        tbl = Table(title=f"{obj_name}s", box=box.ROUNDED)

        for col in cols:
            tbl.add_column(col)

        for row in rows:
            tbl.add_row(*row)
        self._io.print()
        self._io.print(tbl)
        self._io.print()


if __name__ == "__main__":
    app = ShopManager()
    app.run()
