from app import app

def test_hello():
    r = app.test_client().get('/hello?name=TEST')
    assert r.status_code == 200
    assert b'Hello, TEST' in r.data
