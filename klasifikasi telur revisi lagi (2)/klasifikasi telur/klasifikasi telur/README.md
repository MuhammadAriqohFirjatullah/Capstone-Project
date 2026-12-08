# Eggora — Deteksi dan Klasifikasi Telur

Eggora adalah prototipe aplikasi web berbasis Flask dan Ultralytics YOLO untuk mendeteksi telur dari gambar atau kamera, menampilkan bounding box, serta memberikan prediksi kelas.


## Latar Belakang

Pemeriksaan telur secara manual dapat memerlukan waktu dan menghasilkan penilaian yang berbeda antar-pengamat. Proyek ini mengeksplorasi penggunaan pengolahan citra dan computer vision untuk membantu mendeteksi serta menampilkan prediksi kelas telur.

## Tujuan

- Mendeteksi dan menghitung telur pada gambar.
- Menampilkan posisi telur menggunakan bounding box.
- Menampilkan prediksi kelas dan confidence model.
- Menyediakan pengukuran diameter dalam cm ketika skala marker ArUco yang valid tersedia.

## Fitur

- Unggah gambar JPG/PNG atau scan menggunakan kamera.
- Deteksi beberapa telur dalam satu gambar dan tampilkan bounding box berwarna.
- Tampilkan kelas prediksi dan confidence dari model YOLO.
- Tampilkan diameter dalam cm hanya jika marker ArUco terdeteksi dan skalanya valid.
- Simpan hasil deteksi ke halaman histori.

## Alur Sistem

1. Pengguna mengambil gambar menggunakan kamera atau mengunggah berkas JPG/PNG.
2. Flask meneruskan gambar ke model YOLO pada `models/best.pt`.
3. Kandidat deteksi diperiksa dan bounding box ditampilkan pada gambar hasil.
4. Aplikasi menampilkan jumlah telur, kelas prediksi, confidence, dan histori.
5. Jika marker ArUco terdeteksi dengan skala valid, diameter ditampilkan dalam cm; tanpa marker, kolom diameter disembunyikan.

## Cara Kerja dan Batasan

- Lima kelas (Ekstra Besar, Jumbo, Besar, Sedang, Kecil) berasal dari label pada data latih. YOLO memprediksi kelas dari pola visual; kelas **tidak ditentukan oleh ambang diameter**.
- Tanpa marker, kolom diameter tidak ditampilkan karena ukuran piksel saja bukan ukuran fisik yang terkalibrasi.
- Pengukuran cm memakai marker `DICT_4X4_50` dengan panjang sisi yang diasumsikan **5 cm**. Marker dan telur harus berada pada bidang/jarak yang sama.
- Uji internal awal untuk klasifikasi lima kelas menggunakan diameter saja memperoleh akurasi **28,06%** pada data test terpisah. Hasil ini belum memadai untuk klaim klasifikasi diameter yang tervalidasi.
- Hasil deteksi dipengaruhi pencahayaan, fokus, sudut kamera, dan kualitas gambar.

## Teknologi

- Flask untuk web app dan endpoint scan.
- Ultralytics YOLO untuk deteksi dan prediksi kelas.
- OpenCV dan NumPy untuk pemrosesan citra dan marker ArUco.
- Pillow untuk membaca serta menyimpan gambar.
- SQLite untuk menyimpan histori lokal.

## Persyaratan

- Windows dengan Python 3.10
- Bobot model `models/best.pt`
- Dependensi pada `requirements.txt`

## Instalasi dan Menjalankan

Buka PowerShell pada folder proyek, lalu jalankan:

```powershell
py -3.10 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe app_flask.py
```

Buka alamat yang ditampilkan Flask, biasanya `https://127.0.0.1:5000`. Sertifikat HTTPS lokal bersifat self-signed; browser mungkin meminta konfirmasi. Jangan bagikan `key.pem`.

Panduan untuk kamera ponsel dan pemecahan masalah ada di [docs/README_MENJALANKAN.md](docs/README_MENJALANKAN.md).

## Deploy ke Render

Blueprint Render ada di `render.yaml` pada root repositori. Hubungkan repositori GitHub ke Render, pilih **New > Blueprint**, lalu deploy layanan `eggora`.

Layanan gratis dapat tidur setelah tidak aktif, memakai filesystem sementara, dan dibatasi memori. Karena PyTorch/YOLO cukup berat, proses model mungkin kehabisan memori pada paket gratis. Histori SQLite dan gambar hasil juga tidak bertahan setelah restart atau deploy ulang.

## Demo sementara tanpa kartu melalui Codespaces

Branch `render-deploy` menyertakan konfigurasi `.devcontainer` untuk menjalankan aplikasi dan meneruskan port 7860 secara publik. Dari GitHub, pilih branch `render-deploy`, buka **Code > Codespaces > Create codespace**. Setelah build selesai, gunakan URL pada tab **Ports**. URL hanya aktif selama Codespace berjalan; hentikan Codespace setelah demo agar kuota gratis tidak terpakai.

GitHub personal account menyertakan kuota Codespaces gratis bulanan, tetapi ini adalah preview sementara, bukan hosting 24/7. Aplikasi tidak memiliki login, jadi siapa pun yang memiliki URL publik bisa mengirim scan dan mengubah histori sementara.

## Pengukuran Batch (Opsional)

`measurement.py` memproses foto di `pribadi/multi telur/` dan menyimpan CSV audit di `measurement/`. Folder foto tersebut merupakan data lokal dan tidak disertakan dalam repositori.

```powershell
.\.venv\Scripts\python.exe measurement.py
```

## Pengujian

Tes proyek berada di `tests/` dan dapat dijalankan dengan:

```powershell
.\.venv\Scripts\python.exe -m pytest tests
```

## Struktur Proyek

- `app_flask.py` — aplikasi web dan endpoint scan.
- `measurement.py` — pengukuran batch opsional.
- `models/` — bobot model.
- `templates/` dan `static/` — halaman dan aset web.
- `docs/` — panduan menjalankan, struktur folder, dan dokumentasi PCD.
- `tools/` — skrip bantu dan eksperimen.
- `tests/` — tes otomatis.

Dataset, foto lokal, histori, hasil scan, dan arsip pelatihan tidak diperlukan untuk menjalankan web app; file lokal tersebut dikecualikan melalui `.gitignore`.
