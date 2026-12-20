# Praktik 7: tiga cara salah menghitung tabel yang sudah benar (memakai tabel penuh 620 model di hasil/)
import csv, statistics

baca = lambda n: list(csv.DictReader(open(f"hasil/{n}.csv", encoding="utf-8")))
V, M, T, MT = baca("varian"), baca("model"), baca("tag"), baca("model_tag")

# 1. Harga 0 bukan gratis: itu harga yang disembunyikan
mentah = [int(v["harga_mentah"]) for v in V]
tampil = [int(v["harga_idr"]) for v in V if v["harga_idr"]]
print("rata-rata harga, 0 ikut dihitung :", round(statistics.mean(mentah)))
print("rata-rata harga, 0 dibuang       :", round(statistics.mean(tampil)))

# 2. Varian kembar bukan duplikat: tiap PLU satu perhiasan fisik
kunci = {(v["produk_warna_id"], v["hollow_size"], v["total_carat"], v["harga_mentah"]) for v in V}
print("varian (PLU)                     :", len(V))
print("sesudah 'buang duplikat'         :", len(kunci))

# 3. Kolom category bukan kategori
print("model ber-category 'ring'        :", sum(m["category"] == "ring" for m in M))
cincin_tag = {r["model_guid"] for r in MT if r["tag_slug"] == "rings"}
print("model bertag Cincin              :", len(cincin_tag))
print("model tanpa tag kategori         :", len(M) - len({r["model_guid"] for r in MT if r["tag_slug"] in
      {t["slug"] for t in T if t["type"] == "category"}}))
