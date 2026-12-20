# Praktik 8: apakah berkas beku di tanganmu masih sama byte demi byte dengan yang dicatat MANIFEST?
import hashlib, re

for baris in open("snapshot/MANIFEST.md", encoding="utf-8"):
    m = re.match(r"\| `([^`]+)` \|.*\| `([0-9a-f]{64})` \|", baris)
    if m:
        nama, catat = m.groups()
        hitung = hashlib.sha256(open(f"snapshot/{nama}", "rb").read()).hexdigest()
        print(f"{nama[:50]:50} {'cocok' if hitung == catat else 'BEDA'}")
