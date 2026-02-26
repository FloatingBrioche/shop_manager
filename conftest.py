from pytest import fixture

from src.db_connection import DatabaseConnection


@fixture
def db_connection():
    conn = DatabaseConnection()
    conn.connect()
    conn.seed()
    return conn


@fixture
def reseed(db_connection):
    db_connection.seed()
