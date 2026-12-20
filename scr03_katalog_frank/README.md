# SCR-03 · Peta Harga Pesaing dari Halaman Tanpa API

Bahan latihan untuk modul SCR-03 Windata. Modul ini mengajarkan cara mengurai katalog perhiasan
Frank & co. (`frankandcojewellery.com`) dari halaman produk yang datanya tertanam untuk
peramban, lalu menghitung peta harga per kategori.

Ikuti tutorialnya di LMS Windata, halaman 01 sampai 12. Folder ini berisi semua berkas yang
tutorial minta kamu unduh.

## Yang kamu perlukan

- Python 3. Tidak ada pustaka yang perlu dipasang; semua praktik memakai pustaka bawaan.
- Terminal yang dibuka **di folder ini** (`scr03_katalog_frank/`). Semua perintah di tutorial
  memakai jalur relatif seperti `snapshot/...` dan `hasil/...`.

Uji Python-mu:

```
python -c "import re, json, csv, hashlib, urllib.robotparser; print('siap')"
```

Kalau `python` tidak dikenal, pakai `python3`.

## Isi folder

| Folder atau berkas | Isi | Dipakai di |
|---|---|---|
| `snapshot/` | Enam halaman produk beku, `robots.txt`, tiga sitemap, dan `MANIFEST.md` berisi SHA-256 tiap berkas | Praktik 2 sampai 6, dan 8 |
| `snapshot/MANIFEST_PENUH.md` | Catatan tarikan penuh 620 halaman: waktu, status, ukuran, SHA-256 | Halaman 07 |
| `hasil/` | Tabel penuh 620 model hasil pengurai: `model`, `produk_warna`, `varian`, `batu`, `tag`, `model_tag`, `masalah` | Praktik 7, halaman 08 dan 12 |
| `analisis.py` | Kategori berlapis dan peta harga. Menulis `hasil/model_kategori.csv` dan `hasil/peta_harga.csv` | Halaman 08 dan 12 |
| `jawaban/` | Skrip praktik yang sudah jadi | Hanya untuk mencocokkan |

## Urutan praktik

Tulis tiap skrip sendiri di folder ini, dengan nama yang sama dengan di tabel. Keluaran yang
benar ada di halaman tutorialnya.

| Praktik | Halaman | Skrip | Perintah |
|---|---|---|---|
| 1 | 01 | (menyiapkan folder) | perintah uji Python di atas |
| 2 | 02 | `recon.py` | `python recon.py` |
| 3 | 04 | `cari.py` | `python cari.py snapshot/<halaman>.html <harga>` |
| 4 | 05 | `urai.py` | `python urai.py` |
| 5 | 06 | `ratakan.py` | `python ratakan.py` |
| 6 | 07 | `validasi.py` | `python validasi.py` |
| 7 | 08 | `jebakan.py` | `python jebakan.py` |
| 8 | 09 | `cek_sidik.py` | `python cek_sidik.py` |

Praktik 5, 6, dan 8 mengimpor `urai.py`. Simpan `urai.py` di folder ini sebelum menjalankan
ketiganya.

Untuk halaman 08 dan 12, jalankan juga `python analisis.py` sekali.

## Kalau keluaranmu berbeda

1. Jalankan `python cek_sidik.py` (atau `python jawaban/cek_sidik.py`). Semua baris harus
   `cocok`. Kalau ada `BEDA`, berkas beku di tanganmu berubah; halaman 09 menjelaskan cara
   memeriksanya. Penyebab paling umum: akhir baris diubah oleh git atau editor.
2. Jalankan skrip jadi dari folder ini, misalnya `python jawaban/validasi.py`, lalu bandingkan
   dengan keluaranmu.

## Aturan latihan

- **Praktik 1 sampai 8 tidak mengirim satu permintaan pun ke situs Frank & co.** Semuanya
  berjalan pada berkas di folder ini. Jangan ganti jalur `snapshot/` dengan alamat situs.
- **Challenge di halaman 10** memakai situs yang hidup (54 halaman toko di
  `snapshot/sitemap-stores.xml`). Pakai identitas jujur, jeda 3 detik tiap permintaan, dan
  berhenti pada respons pertama yang bukan 200. Jangan memakai jalur `/x-api/`.
- Jangan mengubah isi `snapshot/`. Simpan berkasmu sendiri di luar folder itu.

## Asal data

Halaman di `snapshot/` dan tabel di `hasil/` berasal dari halaman publik
`frankandcojewellery.com`, ditarik 9 sampai 10 Desember 2026, satu permintaan tiap 3 detik.
Isinya tetap milik Frank & co. Bahan ini hanya untuk latihan di kelas Windata. **Jangan
menerbitkan ulang berkas ini**, termasuk di repo publik atau portofolio. Di portofolio, tampilkan
kode, ringkasan angka, dan gambarmu sendiri.
