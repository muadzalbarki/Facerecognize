import cv2
import csv
import sys
from datetime import datetime

# ================= LOAD MODEL =================
recognizer = cv2.face.LBPHFaceRecognizer_create()
recognizer.read("trainer/trainer.yml")

face_detector = cv2.CascadeClassifier(
    "haarcascade_frontalface_default.xml"
)

# ================= LOAD NAMA =================
names = {}
with open("names.txt") as f:
    for line in f:
        pid, name = line.strip().split(";")
        names[int(pid)] = name

# ================= SIMPAN ABSEN =================
def simpan_absen(id_, name):
    tanggal = datetime.now().strftime("%Y-%m-%d")
    jam = datetime.now().strftime("%H:%M:%S")

    # Jika file belum ada, tulis header
    try:
        with open("absen.csv", "x", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["ID", "Nama", "Tanggal", "Jam"])
    except FileExistsError:
        pass

    with open("absen.csv", "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([id_, name, tanggal, jam])


# ================= BUKA KAMERA =================
cam = cv2.VideoCapture(1, cv2.CAP_V4L2)

if not cam.isOpened():
    print("")
    sys.exit(1)

print(name)

# ================= LOOP RECOGNITION =================
while True:
    ret, frame = cam.read()
    if not ret:
        continue

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_detector.detectMultiScale(
        gray,
        scaleFactor=1.3,
        minNeighbors=5
    )

    for (x, y, w, h) in faces:
        id_, confidence = recognizer.predict(
            gray[y:y+h, x:x+w]
        )

        if confidence < 70:
            name = names.get(id_, "Unknown")

            # Simpan absen
            simpan_absen(id_, name)

            # Tampilkan di layar
            cv2.rectangle(frame, (x,y), (x+w,y+h), (0,255,0), 2)
            cv2.putText(
                frame,
                f"{name} - ABSEN BERHASIL",
                (x, y-10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0,255,0),
                2
            )

            cv2.imshow("Absen Wajah", frame)
            cv2.waitKey(800)  # tampil sebentar

            # Tutup kamera
            cam.release()
            cv2.destroyAllWindows()

            # KIRIM NAMA KE WEB
            print(name)
            sys.exit(0)

        else:
            cv2.rectangle(frame, (x,y), (x+w,y+h), (0,0,255), 2)
            cv2.putText(
                frame,
                "Unknown",
                (x, y-10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0,0,255),
                2
            )

    # ================= TAMPILKAN KAMERA =================
    cv2.imshow("Absen Wajah", frame)

    # ESC manual (opsional)
    if cv2.waitKey(1) & 0xFF == 27:
        break

# ================= CLEAN EXIT =================
cam.release()
cv2.destroyAllWindows()
print("")
