from app import app, clasificar


def test_home_returns_ok():
    client = app.test_client()
    response = client.get("/")
    assert response.status_code == 200
    assert response.get_json()["status"] == "ok"


def test_disk_returns_expected_fields():
    client = app.test_client()
    response = client.get("/disk")
    assert response.status_code == 200
    data = response.get_json()
    for field in ("total_gb", "used_gb", "usage_percent", "level"):
        assert field in data


def test_clasificar_levels():
    assert clasificar(50) == "normal"
    assert clasificar(80) == "WARNING"
    assert clasificar(90) == "CRITICAL"



def test_security_headers_present():
    client = app.test_client()
    response = client.get("/")
    assert response.headers["X-Content-Type-Options"] == "nosniff"
    assert response.headers["X-Frame-Options"] == "DENY"
    assert "default-src 'none'" in response.headers["Content-Security-Policy"]
    assert response.headers["Referrer-Policy"] == "no-referrer"
    assert response.headers["Cache-Control"] == "no-store"


def test_not_found_returns_json():
    client = app.test_client()
    response = client.get("/noexiste")
    assert response.status_code == 404
    assert response.get_json() == {"error": "not found"}


def test_method_not_allowed_returns_json():
    client = app.test_client()
    response = client.post("/")
    assert response.status_code == 405
    assert response.get_json() == {"error": "method not allowed"}
