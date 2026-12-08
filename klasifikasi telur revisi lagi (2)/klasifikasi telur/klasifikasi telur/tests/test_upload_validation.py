import io

from app_flask import app


def test_upload_tanpa_file():
    app.config["TESTING"] = True
    client = app.test_client()

    response = client.post("/scan", data={})

    assert response.status_code == 400
    assert b"Pilih gambar atau ambil foto dari kamera terlebih dahulu." in response.data


def test_upload_format_tidak_didukung():
    app.config["TESTING"] = True
    client = app.test_client()

    response = client.post(
        "/scan",
        data={"file": (io.BytesIO(b"isi file uji"), "dokumen.txt")},
        content_type="multipart/form-data",
    )

    assert response.status_code == 400
    assert b"Format file harus JPG, JPEG, atau PNG." in response.data



def test_upload_gambar_rusak():
    app.config["TESTING"] = True
    client = app.test_client()

    response = client.post(
        "/scan",
        data={
            "file": (
                io.BytesIO(b"ini bukan isi gambar yang valid"),
                "gambar.jpg",
            )
        },
        content_type="multipart/form-data",
    )

    assert response.status_code == 500
    assert b"Terjadi kesalahan saat memproses gambar:" in response.data



def test_upload_melebihi_batas_ukuran():
    app.config["TESTING"] = True
    app.config["MAX_CONTENT_LENGTH"] = 1024
    client = app.test_client()

    response = client.post(
        "/scan",
        data={
            "file": (
                io.BytesIO(b"x" * 2048),
                "gambar.jpg",
            )
        },
        content_type="multipart/form-data",
    )

    assert response.status_code == 413
