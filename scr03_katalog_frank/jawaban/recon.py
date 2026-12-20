# Praktik 2: membaca robots.txt dan sitemap dari berkas beku, sebelum satu permintaan pun dikirim
import re, urllib.robotparser

rp = urllib.robotparser.RobotFileParser()
rp.parse(open("snapshot/robots.txt", encoding="utf-8").read().splitlines())
UA = "riset-katalog/0.1"
for jalur in ["/id/products/bright-love-earrings", "/search?q=cincin", "/accounts", "/x-api/v2/models"]:
    print(f"{jalur:38} boleh={rp.can_fetch(UA, 'https://frankandcojewellery.com' + jalur)}")

loc = re.findall(r"<loc>([^<]+)</loc>", open("snapshot/sitemap-products.xml", encoding="utf-8").read())
print("loc di sitemap produk :", len(loc))
print("  di antaranya /id/   :", sum("/id/products/" in u for u in loc))
print("  di antaranya /en/   :", sum("/en/products/" in u for u in loc))
