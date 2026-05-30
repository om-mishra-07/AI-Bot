from __future__ import annotations

import tempfile
from pathlib import Path

import pytest

from jarvis.memory.database import Database
from jarvis.memory.repository import Repository


@pytest.fixture
def temp_db():
    with tempfile.TemporaryDirectory() as td:
        db = Database(Path(td) / "test.db")
        db.initialize()
        yield db


@pytest.fixture
def repo(temp_db):
    return Repository(temp_db)


class DummyOllama:
    def __init__(self, response: str = ""):
        self.response = response

    def chat_stream(self, messages, model=None, on_token=None):
        if on_token:
            for ch in self.response:
                on_token(ch)
        return self.response
