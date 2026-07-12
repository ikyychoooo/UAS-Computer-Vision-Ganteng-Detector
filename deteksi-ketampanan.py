import cv2
import random
import numpy as np
from cvzone.FaceDetectionModule import FaceDetector

# Buka Kamera Laptop
cap = cv2.VideoCapture(0)

# Inisialisasi Detektor Wajah
detector = FaceDetector()

# Daftar negara untuk seru-seruan
negara_list = ["Korea", "Jepang", "Prancis", "Italia", "Indonesia", "Brasil"]

# Variabel untuk mengunci hasil agar tidak berubah-ubah setiap frame
hasil_kegantengan = {}

print("Aplikasi berjalan. Tekan 'q' pada keyboard untuk keluar.")

while True:
    success, img = cap.read()
    if not success:
        break

    # 1. Balik gambar biar kayak cermin
    img = cv2.flip(img, 1)

    # 2. FILTER ESTETIK: Haluskan kulit wajah (Bilateral Filter)
    # Ini membuat kulit mulus tapi detail mata & alis tetap tajam (efek filter IG)
    img_smooth = cv2.bilateralFilter(img, d=9, sigmaColor=75, sigmaSpace=75)

    # 3. KOREKSI WARNA: Naikkan sedikit kecerahan (brightness) & kontras 
    # Biar wajah kelihatan bersih, cerah alami, dan gak abu-abu
    # alpha = kontras (1.0 - 3.0), beta = kecerahan (0 - 100)
    img_aesthetic = cv2.convertScaleAbs(img_smooth, alpha=1.1, beta=15)

    # 4. Deteksi wajah menggunakan gambar yang sudah estetik
    img_aesthetic, bboxs = detector.findFaces(img_aesthetic, draw=True)

    if bboxs:
        for i, bbox in enumerate(bboxs):
            x, y, w, h = bbox['bbox']
            
            # Jika wajah baru terdeteksi, kunci nilai persentase dan negara
            if i not in hasil_kegantengan:
                persentase = random.randint(85, 100)
                asal_negara = random.choice(negara_list)
                hasil_kegantengan[i] = {"persen": persentase, "negara": asal_negara}
            
            # Ambil nilai yang sudah dikunci
            data = hasil_kegantengan[i]
            
            # Tampilkan teks hasil di atas kotak wajah
            cv2.putText(img_aesthetic, f"Tingkat Ganteng: {data['persen']}%", (x, y - 40), 
                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
            cv2.putText(img_aesthetic, f"Mirip Cowo: {data['negara']}", (x, y - 15), 
                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 0), 2)
    else:
        # Jika tidak ada wajah di kamera, reset data
        hasil_kegantengan.clear()

    # Tampilkan layar utama dengan filter estetik
    cv2.imshow("Ganteng Detector AI + Glow Filter", img_aesthetic)
    
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()