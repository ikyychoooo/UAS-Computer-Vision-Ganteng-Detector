# UAS Project: Computer Vision - Ganteng Detector AI + Glow Filter

Project Computer Vision ini dibuat untuk memenuhi tugas UAS mata kuliah Computer Vision di Universitas PGRI Madiun (UNIPMA). Aplikasi ini berfungsi untuk mendeteksi wajah manusia secara real-time, mengaplikasikan filter kecantikan estetik (smoothing kulit & perbaikan kontras), serta menampilkan tingkat ketampanan dan prediksi asal negara secara interaktif.

## 1. Fungsi & Fitur Aplikasi
* **Real-time Face Tracking**: Sistem secara otomatis melacak dan mengunci posisi wajah pengguna menggunakan modul bawaan `cvzone.FaceDetectionModule`.
* **Aesthetic Glow Filter**: Menghaluskan tekstur kulit wajah menggunakan *Bilateral Filter* serta menaikkan tingkat kecerahan (*brightness* & *contrast*) secara otomatis agar visual kamera bersih dan tidak abu-abu.
* **Interactive Smart Rating**: Menampilkan persentase tingkat ketampanan (minimal 85% ke atas) dan prediksi kemiripan asal negara yang terkunci stabil pada setiap wajah yang terdeteksi.

## 2. Instalasi & Persiapan Environment
Ikuti langkah-langkah berikut untuk menjalankan project di perangkat lokal:

1. Pastikan Python sudah terinstal pada sistem Anda.
2. Buka terminal atau Command Prompt di direktori proyek ini.
3. Jalankan perintah berikut untuk menginstal seluruh pustaka yang diperlukan:
   ```bash
   pip install -r requirements.txt
## 3. Cara Kerja Sistem
Input Video: Program membuka akses kamera lokal/webcam menggunakan fungsi cv2.VideoCapture(0).

Pra-pemrosesan Gambar (Filtering):

Frame kamera dihaluskan dengan cv2.bilateralFilter untuk menyamarkan noda kulit tanpa mengaburkan detail tajam pada mata atau alis.

Tingkat kontras dan kecerahan disesuaikan lewat fungsi cv2.convertScaleAbs untuk memberikan efek visual yang bersih dan cerah.

Deteksi Objek Wajah: Gambar yang telah difilter kemudian diproses oleh kelas FaceDetector() dari pustaka cvzone guna mendeteksi koordinat batas wajah (bounding box).

Kalkulasi & Visualisasi: Setelah wajah terdeteksi, sistem mengunci data indeks wajah dan menampilkan visualisasi kotak ungu/hijau beserta teks penilaian persentase dan asal negara secara real-time di layar.

## 4. Tampilan Hasil (Persiapan Mini Expo)
Aplikasi ini menampilkan jendela interaktif yang langsung memetakan wajah beserta status deteksinya secara real-time:

![Tampilan Hasil Aplikasi](60f8eb2a-f850-4952-927b-a42179b4fc8f.jpg)

Deteksi Wajah Otomatis: Aplikasi akan memunculkan kotak pembungkus wajah secara pas begitu wajah berada di depan kamera.

Informasi Interaktif: Di atas kotak wajah akan langsung muncul teks: Tingkat Ganteng: XX% dan Mirip Cowo: [Negara].

Optimalisasi Visual: Efek visual kulit wajah terlihat lebih cerah, mulus, dan optimal untuk langsung dipresentasikan saat sesi Mini Expo berlangsung.
