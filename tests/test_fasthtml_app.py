from fasthtml_app import app

from starlette.testclient import TestClient


client = TestClient(app)


def test_root_renders_ok():
    resp = client.get("/")
    assert resp.status_code == 200
    html = resp.text
    assert "Minimalistic SundRoot Website" in html
    assert "How do we weave life nurturing social fabric?" in html

