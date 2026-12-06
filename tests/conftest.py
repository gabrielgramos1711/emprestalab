import os
import sys
from datetime import date

import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from app import create_app  # noqa: E402


@pytest.fixture
def client(tmp_path):
    app = create_app({"DATABASE": str(tmp_path / "teste.db"),
                      "TESTING": True,
                      "HOJE": date(2026, 12, 4)})
    c = app.test_client()
    c.post("/login", data={"login": "admin", "senha": "Admin@123"})
    return c
