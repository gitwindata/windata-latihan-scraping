# Praktik 3: di mana harganya tinggal? Cari satu angka harga di tiga tempat di halaman yang sama
import re, sys

html = open(sys.argv[1], encoding="utf-8").read()
harga = sys.argv[2]                                  # mis. 9360000

skrip = re.findall(r"<script[^>]*>(.*?)</script>", html, re.S)
teks = re.sub(r"<script.*?</script>|<style.*?</style>|<[^>]+>", " ", html, flags=re.S)
ld = [s for s in re.findall(r'<script type="application/ld\+json"[^>]*>(.*?)</script>', html, re.S)]
rsc = [s for s in skrip if s.startswith("self.__next_f.push")]

print("ukuran halaman     :", len(html), "karakter")
print("teks terlihat      :", len(teks.split()), "kata;", "harga ada" if harga in teks.replace(".", "") else "harga TIDAK ada")
print("blok JSON-LD       :", len(ld), "blok;", sum(harga in s for s in ld), "memuat harga")
print("potongan RSC       :", len(rsc), "potongan;", sum(harga in s for s in rsc), "memuat harga")
print("kata initialData   :", html.count("initialData"), "kali")
