# Praktik 4: gabungkan payload RSC, lalu ambil objek "initialData" sebagai dict Python
import re, json, glob

def rsc(html):
    potong = re.findall(r'self\.__next_f\.push\(\[1,(".*?")\]\)</script>', html, re.S)
    return "".join(json.loads(p) for p in potong)     # tiap potongan adalah string JSON

def initial_data(html):
    teks = rsc(html)
    i = teks.index('"initialData":') + len('"initialData":')
    obj, _ = json.JSONDecoder().raw_decode(teks, i)   # baca SATU objek, berhenti di kurung penutupnya
    return obj

if __name__ == "__main__":
    for f in sorted(glob.glob("snapshot/id__products__*.html")):
        d = initial_data(open(f, encoding="utf-8").read())
        varian = sum(len(p["variants"] or []) for p in d["products"])
        print(f'{d["slug"][:44]:44} warna={len(d["products"])} varian={varian}')
