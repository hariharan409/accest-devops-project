
import pytest
from app.ACEest_Fitness import create_app

@pytest.fixture
def client():
    app = create_app({'TESTING': True})
    with app.test_client() as client:
        yield client

def test_health(client):
    resp = client.get('/health')
    assert resp.status_code == 200
    assert resp.get_json().get('status') == 'ok'

def test_list_members(client):
    resp = client.get('/api/members')
    assert resp.status_code == 200
    data = resp.get_json()
    assert isinstance(data, list)
