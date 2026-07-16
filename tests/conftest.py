import copy

import pytest
from fastapi.testclient import TestClient

from src.app import activities, app


@pytest.fixture(autouse=True)
def client():
    """Provide a fresh TestClient and restore activity state after each test."""
    original_activities = copy.deepcopy(activities)
    with TestClient(app) as client:
        yield client
    activities.clear()
    activities.update(original_activities)
