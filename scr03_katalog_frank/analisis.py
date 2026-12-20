"""Menjawab pertanyaan modul dari tabel hasil: peta harga Frank & co. per kategori.

Pemakaian (dari folder assets/):  python -I analisis.py
Menulis hasil/model_kategori.csv dan hasil/peta_harga.csv. Hanya pustaka bawaan.

Kategori diturunkan berlapis, karena tidak ada satu kolom pun yang lengkap:
  1. tag bertipe `category` (533 model punya)
  2. kata kunci di NAMA model (cincin kawin hampir semuanya tidak bertag)
  3. kolom `category` situs, hanya kalau bernilai ring/bangle
  4. sisanya: "Tak terklasifikasi"
Harga masuk model = harga varian terendah yang TAMPIL (harga tersembunyi tidak ikut).
"""
import csv, pathlib, statistics, collections

H = pathlib.Path(__file__).resolve().parent / "hasil"
baca = lambda n: list(csv.DictReader(open(H / f"{n}.csv", encoding="utf-8")))
M, PW, V, T, MT = (baca(n) for n in ["model", "produk_warna", "varian", "tag", "model_tag"])

TAG = {t["slug"]: t["name_id"] for t in T if t["type"] == "category"}
KATA = [("earring", "Anting"), ("stud", "Anting"), ("huggie", "Anting"),
        ("bangle", "Gelang"), ("bracelet", "Gelang"),
        ("pendant", "Kalung & Liontin"), ("necklace", "Kalung & Liontin"), ("charm", "Kalung & Liontin"),
        ("brooch", "Bros"), ("ring", "Cincin")]          # "ring" terakhir: "earring" juga memuat "ring"
KOLOM = {"ring": "Cincin", "bangle": "Gelang"}

tag_model = {r["model_guid"]: TAG[r["tag_slug"]] for r in MT if r["tag_slug"] in TAG}


def kategori(m):
    if m["model_guid"] in tag_model:
        return tag_model[m["model_guid"]], "tag"
    nama = m["nama"].lower()
    for kata, k in KATA:
        if kata in nama:
            return k, "nama"
    if m["category"] in KOLOM:
        return KOLOM[m["category"]], "kolom category"
    return "Tak terklasifikasi", "-"


tipe = {p["produk_warna_id"]: p["catalog_type"] for p in PW}
harga = collections.defaultdict(list)
for v in V:
    if v["harga_idr"]:
        harga[v["model_guid"]].append(int(v["harga_idr"]))

baris_mk = []
for m in M:
    k, asal = kategori(m)
    baris_mk.append({"model_guid": m["model_guid"], "slug": m["slug"], "kategori": k, "asal_kategori": asal,
                     "harga_masuk": min(harga[m["model_guid"]]) if harga[m["model_guid"]] else ""})
with open(H / "model_kategori.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(baris_mk[0])); w.writeheader(); w.writerows(baris_mk)

kat = {b["model_guid"]: b["kategori"] for b in baris_mk}
ringkas = []
for k in sorted(set(kat.values())):
    mk = [b for b in baris_mk if b["kategori"] == k]
    hm = sorted(int(b["harga_masuk"]) for b in mk if b["harga_masuk"])
    pws = [p for p in PW if kat[p["model_guid"]] == k]
    beli = [p for p in pws if p["catalog_type"] == "purchasable"]
    vb = [v for v in V if tipe[v["produk_warna_id"]] == "purchasable" and kat[v["model_guid"]] == k]
    q = statistics.quantiles(hm, n=4) if len(hm) >= 2 else [None] * 3
    ringkas.append({
        "kategori": k, "model": len(mk), "model_berharga_tampil": len(hm),
        "harga_masuk_min": hm[0] if hm else "", "harga_masuk_q1": round(q[0]) if hm else "",
        "harga_masuk_median": round(statistics.median(hm)) if hm else "",
        "harga_masuk_q3": round(q[2]) if hm else "", "harga_masuk_maks": hm[-1] if hm else "",
        "produk_warna": len(pws), "produk_warna_purchasable": len(beli),
        "persen_purchasable": round(100 * len(beli) / len(pws), 1) if pws else "",
        "unit_purchasable": len(vb),
    })
with open(H / "peta_harga.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(ringkas[0])); w.writeheader(); w.writerows(ringkas)
for r in ringkas:
    print(f'{r["kategori"]:18} {r["model"]:4} model  median Rp{r["harga_masuk_median"]:>12,}  '
          f'beli online {r["persen_purchasable"]:>5}%  unit {r["unit_purchasable"]}'.replace(",", "."))
