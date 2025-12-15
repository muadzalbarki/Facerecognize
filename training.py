import cv2
import numpy as np
import os

DATASET_PATH = "dataset"
TRAINER_PATH = "trainer/trainer.yml"

os.makedirs("trainer", exist_ok=True)

recognizer = cv2.face.LBPHFaceRecognizer_create()

faces = []
ids = []

print("[INFO] Mulai training...")

for folder in os.listdir(DATASET_PATH):
    folder_path = os.path.join(DATASET_PATH, folder)

    if not os.path.isdir(folder_path):
        continue

    try:
        id_ = int(folder)
    except ValueError:
        continue

    for file in os.listdir(folder_path):
        img_path = os.path.join(folder_path, file)

        gray = cv2.imread(img_path, cv2.IMREAD_GRAYSCALE)
        if gray is None:
            continue

        faces.append(gray)
        ids.append(id_)

# ===== VALIDASI =====
if len(faces) == 0:
    print("[ERROR] Dataset kosong, training dibatalkan")
    exit(1)

ids = np.array(ids)

recognizer.train(faces, ids)
recognizer.save(TRAINER_PATH)

try:
    recognizer.train(faces, ids)
    recognizer.save(TRAINER_PATH)
    print("[INFO] Training selesai")
except Exception as e:
    print("[ERROR] Training gagal:", e)
