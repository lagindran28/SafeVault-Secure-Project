import pytest
from app import app, validate_input

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as c:
        yield c

def test_sql_injection_blocked(client):
    # Attempt classic payload - should NOT log in
    r = client.post('/login', data={'username': "' OR '1'='1", 'password': 'anything123'})
    assert r.status_code in [400, 401]

def test_xss_escaped():
    valid, _ = validate_input("<script>alert(1)</script>", "longpassword123")
    assert valid == False

def test_rbac_blocks_non_admin(client):
    r = client.post('/admin/delete')
    assert r.status_code in [401, 302, 403]  # Not logged in as admin

def test_input_validation():
    assert validate_input("ab", "short")[0] == False
    assert validate_input("valid_user", "longpassword123")[0] == True