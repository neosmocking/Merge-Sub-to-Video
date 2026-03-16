# Multi Subtitle Merger (FFmpeg)

Script Python untuk menggabungkan **video + banyak subtitle** menjadi satu file **MKV** dengan bahasa yang terdeteksi otomatis dari nama file subtitle.

Script ini menggunakan **FFmpeg** sehingga prosesnya **tanpa re-encode** (video dan audio tetap kualitas asli).

---

# Fitur

* Mendukung video:

  * mp4
  * mkv
  * mov
  * avi

* Mendukung subtitle:

  * srt
  * ass
  * ssa
  * vtt

* Subtitle otomatis:

  * diberi **nama bahasa**
  * diberi **kode bahasa ISO**
  * **Indonesian otomatis menjadi default subtitle**

* Tidak melakukan re-encode (proses sangat cepat)

---

# Kebutuhan Sistem

## 1. Python

Minimal:

Python 3.8+

Cek versi:

```bash
python --version
```

Jika belum ada Python, install dari:

https://www.python.org/downloads/

---

## 2. FFmpeg

Script ini menggunakan FFmpeg untuk menggabungkan video dan subtitle.

Download:

https://ffmpeg.org/download.html

Setelah install, pastikan FFmpeg bisa dipanggil dari terminal:

```bash
ffmpeg -version
```

Jika muncul versi FFmpeg berarti sudah benar.

---

# Struktur Folder

Contoh folder yang benar:

```
Movie.mkv
Movie.eng.srt
Movie.ind.srt
Movie.jpn.srt
script.py
```

Script akan otomatis mencari subtitle yang memiliki **nama sama dengan video**.

---

# Aturan Penamaan Subtitle

Format wajib:

```
nama_video.kodebahasa.ext
```

Contoh:

```
Movie.eng.srt
Movie.ind.srt
Movie.jpn.srt
```

Penjelasan:

| Bagian | Arti                  |
| ------ | --------------------- |
| Movie  | Nama video harus sama |
| eng    | kode bahasa           |
| srt    | format subtitle       |

---

# Contoh Penamaan yang Benar

```
Movie.mkv
Movie.eng.srt
Movie.ind.srt
Movie.jpn.srt
Movie.spa.srt
Movie.rus.srt
```

---

# Contoh Penamaan yang Salah

Contoh berikut **tidak akan terbaca oleh script**:

```
Movie_english.srt
Subtitle_indonesia.srt
Movie-subtitle.srt
```

Script hanya membaca format:

```
nama_video.kodebahasa.srt
```

---

# Daftar Bahasa yang Didukung

| Code | Language   |
| ---- | ---------- |
| eng  | English    |
| ind  | Indonesian |
| jpn  | Japanese   |
| kor  | Korean     |
| chi  | Chinese    |
| rus  | Russian    |
| spa  | Spanish    |
| fre  | French     |
| ger  | German     |
| ita  | Italian    |
| por  | Portuguese |
| ara  | Arabic     |
| tha  | Thai       |
| vie  | Vietnamese |

Alias juga didukung:

```
en -> English
id -> Indonesian
jp -> Japanese
kr -> Korean
```

---

# Cara Menggunakan

Jalankan script:

```bash
python Merge Sub to Video.py
```

Langkah berikutnya:

1. Window akan muncul
2. Pilih video
3. Script akan otomatis mencari subtitle
4. Video baru akan dibuat

Output:

```
Movie_multi_sub.mkv
```

---

# Hasil di Video Player

Subtitle akan tampil seperti ini:

```
English
Indonesian (Default)
Japanese
Spanish
```

Indonesian akan otomatis menjadi **default subtitle** jika tersedia.

---

# Contoh Hasil Folder

Sebelum:

```
Movie.mkv
Movie.eng.srt
Movie.ind.srt
Movie.jpn.srt
```

Sesudah:

```
Movie.mkv
Movie.eng.srt
Movie.ind.srt
Movie.jpn.srt
Movie_multi_sub.mkv
```

---

# Catatan

Script ini:

* Tidak mengubah kualitas video
* Tidak mengubah audio
* Hanya menggabungkan subtitle

Karena menggunakan:

```
-c copy
```

sehingga proses biasanya hanya beberapa detik.

---

# Troubleshooting

## Subtitle tidak muncul

Pastikan nama file benar:

```
Movie.eng.srt
Movie.ind.srt
```

bukan:

```
Movie_english.srt
subtitle_ind.srt
```

---

## FFmpeg tidak ditemukan

Jika muncul error:

```
ffmpeg not found
```

berarti FFmpeg belum ada di PATH.

Cek dengan:

```
ffmpeg -version
```

---

# Lisensi

Bebas digunakan untuk keperluan pribadi maupun proyek lainnya.
