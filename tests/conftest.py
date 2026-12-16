"""
Pytest session configuration for SOUQ.
Ensures unit/integration tests never accidentally connect to live Neon Postgres
via DATABASE_URL loaded from .env, while allowing explicit monkeypatch.setenv("DATABASE_URL", ...).
"""

import os


def pytest_configure(config):
    # Setting DATABASE_URL to empty string prevents python-dotenv (override=False)
    # from populating it from .env during test imports.
    os.environ["DATABASE_URL"] = ""
