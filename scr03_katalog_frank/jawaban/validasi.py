# Praktik 6: uji tiap halaman terhadap sumber kedua di halaman yang sama (JSON-LD), lalu terhadap dirinya sendiri
import re, json, glob
from urai import initial_data

masalah = []
for f in sorted(glob.glob("snapshot/id__products__*.html")):
    html = open(f, encoding="utf-8").read()
    d = initial_data(html)
    ld = [json.loads(s) for s in re.findall(r'<script type="application/ld\+json"[^>]*>(.*?)</script>', html, re.S)]
    L = next(x for x in ld if x.get("@type") == "Product")
    semua = [(p, v) for p in d["products"] for v in p["variants"] or []]
    tampil = [v["price"] for p, v in semua if p["catalog_type"] != "inquiry_without_price"]
    cek = {
        "productID = guid":       L["productID"] == d["guid"],
        "sku ada di daftar PLU":  L.get("sku") in [v["plu"] for p, v in semua],
        "lowPrice = harga min":   L.get("offers", {}).get("lowPrice") == min(tampil, default=None),
        "highPrice = harga maks": L.get("offers", {}).get("highPrice") == max(tampil, default=None),
        "karat batu = total":     all(abs(sum(s["total_carat"] for s in v["stones"] or []) - v["total_carat"]) < 1e-6 for p, v in semua),
        "harga 0 hanya jika disembunyikan": all((v["price"] == 0) == (p["catalog_type"] == "inquiry_without_price") for p, v in semua),
    }
    gagal = [k for k, ok in cek.items() if not ok]
    masalah += [(d["slug"], k) for k in gagal]
    print(f'{d["slug"][:44]:44} {len(cek) - len(gagal)}/{len(cek)} lolos')
print("masalah:", masalah or "tidak ada")
