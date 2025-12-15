import cv2
import os
import sys
import time

# ================= LOAD CASCADE =================
face_detector = cv2.CascadeClassifier(
    "haarcascade_frontalface_default.xml"
)

# ================= AMBIL NAMA DARI WEB =================
if len(sys.argv) < 2:
    sys.exit(1)

name = sys.argv[1]

os.makedirs("dataset", exist_ok=True)

# ================= AMBIL ID AMAN =================
def get_next_id():
    if not os.path.exists("names.txt"):
        return 1
    with open("names.txt") as f:
        ids = [int(line.split(";")[0]) for line in f if line.strip()]
    return max(ids) + 1 if ids else 1

person_id = get_next_id()
person_path = os.path.join("dataset", str(person_id))
os.makedirs(person_path, exist_ok=True)

# ================= SIMPAN NAMA =================
with open("names.txt", "a") as f:
    f.write(f"{person_id};{name}\n")

# ================= BUKA KAMERA =================
cam = cv2.VideoCapture(1, cv2.CAP_V4L2)

if not cam.isOpened():
    print("ERROR: Kamera tidak bisa dibuka")
    sys.exit(1)

print(f"[INFO] Kamera dibuka untuk {name}")

count = 0
MAX_CAPTURE = 50

# ================= LOOP CAPTURE =================
while True:
    ret, frame = cam.read()
    if not ret:
        continue

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_detector.detectMultiScale(gray, 1.3, 5)

    for (x, y, w, h) in faces:
        if count >= MAX_CAPTURE:
            break

        face_img = gray[y:y+h, x:x+w]
        face_img = cv2.resize(face_img, (200, 200))  # WAJIB
        count += 1

        cv2.imwrite(
            f"{person_path}/{count}.jpg",
            face_img
        )

        cv2.rectangle(frame, (x,y), (x+w,y+h), (0,255,0), 2)
        cv2.putText(
            frame,
            f"{name} {count}/{MAX_CAPTURE}",
            (x, y-10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0,255,0),
            2
        )

    # ================= TAMPILKAN KAMERA =================
    cv2.imshow("Capture Wajah", frame)

    if count >= MAX_CAPTURE:
        break

    if cv2.waitKey(1) & 0xFF == 27:
        break

# ================= MATIKAN KAMERA =================
cam.release()
cv2.destroyAllWindows()

print(f"[INFO] Capture {name} selesai")

time.sleep(0.5)
sys.exit(0)
