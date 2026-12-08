from app_flask import app


def test_health_check():
    response = app.test_client().get("/healthz")

    assert response.status_code == 200
    assert response.json == {"status": "ok"}


def test_klasifikasi_page_uses_existing_template():
    response = app.test_client().get("/klasifikasi")

    assert response.status_code == 200
