import pytest
import pymysql

def pytest_addoption(parser):
    parser.addoption("--host", default="127.0.0.1", help="DB host")
    parser.addoption("--port", default=3306, type=int, help="DB port")
    parser.addoption("--database", default="prestashop", help="DB name")
    parser.addoption("--user", default="root", help="DB user")
    parser.addoption("--password", default="admin", help="DB password")

@pytest.fixture(scope="session")
def connection(request):
    host = request.config.getoption("--host")
    port = request.config.getoption("--port")
    database = request.config.getoption("--database")
    user = request.config.getoption("--user")
    password = request.config.getoption("--password")

    conn = pymysql.connect(
        host=host,
        port=port,
        user=user,
        password=password,
        database=database,
        autocommit=True
    )
    yield conn
    conn.close()