# 🎯 Face Recognition Attendance System (OpenCV + Web)

![Python](https://img.shields.io/badge/Python-3.x-blue)
![OpenCV](https://img.shields.io/badge/OpenCV-Contrib-green)
![Platform](https://img.shields.io/badge/Platform-Linux-orange)
![Status](https://img.shields.io/badge/Status-Academic%20Project-success)

Sistem ini merupakan **aplikasi absensi berbasis pengenalan wajah (Face Recognition)** menggunakan **OpenCV (LBPH)** dengan **Web GUI** sebagai antarmuka pengguna. Sistem dirancang menggunakan arsitektur **client–server**, di mana Web bertindak sebagai client dan Python sebagai backend pemrosesan citra.

---

## 📌 Fitur Utama

* 📷 Capture dataset wajah melalui Web
* 🧠 Training model LBPH otomatis
* ✅ Absensi wajah real-time
* 📄 Penyimpanan absensi ke CSV
* 🌐 Web GUI sederhana & user friendly
* 🔒 Kamera aktif hanya saat dibutuhkan

---

## 🧰 Teknologi yang Digunakan

* Python 3
* OpenCV (opencv-contrib-python)
* Haar Cascade Classifier
* LBPH Face Recognizer
* HTTP Server (SimpleHTTPRequestHandler)
* HTML, CSS, JavaScript

---

## 📂 Struktur Direktori

```bash
Facerecognize/
├── dataset/                # Dataset wajah per ID
│   ├── 1/
│   ├── 2/
│
├── trainer/
│   └── trainer.yml         # Model hasil training
│
├── web/
│   ├── index.html          # Web UI
│   ├── script.js           # Logic request ke server
│   ├── style.css           # Styling
│
├── absen.csv               # Data absensi
├── capture.py              # Capture dataset wajah
├── training.py             # Training model LBPH
├── recognize.py            # Recognition & absensi
├── server.py               # Web server
├── names.txt               # Mapping ID dan nama
├── haarcascade_frontalface_default.xml
```

---

## ⚙️ Instalasi

### 1️⃣ Clone Repository

```bash
git clone https://github.com/username/facerecognize.git
cd facerecognize
```

### 2️⃣ Install Dependency

```bash
pip install opencv-contrib-python numpy
```

---

## ▶️ Menjalankan Aplikasi

### Jalankan Web Server

```bash
python server.py
```

### Akses di Browser

```text
http://localhost:8000
```

---

## 🧪 Alur Kerja Sistem

1. User membuka Web GUI
2. User melakukan **Capture Wajah**
3. Sistem menyimpan dataset ke folder `dataset/`
4. Model dilatih dan disimpan ke `trainer/trainer.yml`
5. User melakukan **Absen Wajah**
6. Data kehadiran tersimpan di `absen.csv`

---

## 🧠 Algoritma

### LBPH (Local Binary Pattern Histogram)

* Stabil terhadap perubahan pencahayaan
* Cocok untuk dataset kecil
* Cepat dan efisien

### Haar Cascade

Digunakan untuk mendeteksi wajah sebelum proses pengenalan.

---

## 🌐 Kenapa Menggunakan Web GUI?

* Lebih mudah digunakan (tanpa CLI)
* Pemisahan UI dan backend
* Mudah dikembangkan ke sistem terdistribusi
* Siap diintegrasikan dengan database / IoT

---

## 📊 Output Sistem

* Dataset wajah → `dataset/`
* Model wajah → `trainer/trainer.yml`
* Data absensi → `absen.csv`

---

## ⚠️ Catatan

* Gunakan pencahayaan yang cukup
* Minimal 30–50 gambar per orang
* Pastikan kamera tidak digunakan aplikasi lain

---

## 🎓 Kegunaan

* Praktikum Computer Vision
* Studi kasus sistem absensi otomatis

---

## 📜 Lisensi

Proyek ini bersifat **open-source** untuk keperluan **akademik dan pembelajaran**.

---

## 👨‍💻 Author

Nama : Mu'adz Al Barki Topik : Machine Learning – KNN Tahun : 2025

###Dikembangkan sebagai proyek pembelajaran Computer Vision & Software Engineering.
