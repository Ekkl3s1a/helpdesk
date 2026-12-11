import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from app.core.config import settings
from app.core.db import Base, get_session
from app.main import create_app
import app.organizations.models  # noqa: F401

test_engine = create_engine(settings.test_database_url)

@pytest.fixture(scope="session", autouse=True)
def create_tables():
    Base.metadata.drop_all(test_engine)
    Base.metadata.create_all(test_engine)
    yield
    Base.metadata.drop_all(test_engine)

@pytest.fixture
def session():
    connection = test_engine.connect()
    transaction = connection.begin()
    with Session(connection, join_transaction_mode="create_savepoint", expire_on_commit=False) as s:
        yield s
    transaction.rollback()
    connection.close()

@pytest.fixture
def client(session):
    app = create_app()
    app.dependency_overrides[get_session] = lambda: session
    return TestClient(app)