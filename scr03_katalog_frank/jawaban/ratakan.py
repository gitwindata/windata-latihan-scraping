# Praktik 5: satu dict bertingkat -> empat tabel datar yang saling menunjuk lewat kunci
import csv, glob
from urai import initial_data

T = {"model": [], "produk_warna": [], "varian": [], "batu": []}
for f in sorted(glob.glob("snapshot/id__products__*.html")):
    d = initial_data(open(f, encoding="utf-8").read())
    T["model"].append({"model_guid": d["guid"], "slug": d["slug"], "nama": d["name"]})
    for i, p in enumerate(d["products"]):
        pw = f'{d["guid"]}#{i}'                        # produk-warna tidak punya id: kita buatkan
        T["produk_warna"].append({"produk_warna_id": pw, "model_guid": d["guid"],
                                  "warna": p["frame_color"]["name"], "catalog_type": p["catalog_type"]})
        for v in p["variants"] or []:
            T["varian"].append({"plu": v["plu"], "produk_warna_id": pw, "ukuran": v["hollow_size"],
                                "berat_g": v["frame_weight"], "karat": v["total_carat"], "harga": v["price"]})
            for s in v["stones"] or []:
                T["batu"].append({"plu": v["plu"], "jenis": s["type"], "karat": s["total_carat"]})

for nama, baris in T.items():
    with open(f"{nama}.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(baris[0])); w.writeheader(); w.writerows(baris)
    print(f"{nama:13} {len(baris):3} baris")
