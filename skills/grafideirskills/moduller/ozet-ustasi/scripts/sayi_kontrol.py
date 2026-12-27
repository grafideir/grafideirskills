#!/usr/bin/env python3
"""Kaynak metin ile özetteki rakamları karşılaştırır.

Kullanım:
    python3 sayi_kontrol.py kaynak.txt ozet.txt

İki liste verir:
  1. Kaynakta olup özette geçmeyen sayılar ve tarihler (bağlamıyla).
     Her biri için "bilerek mi attım?" diye sor; hepsinin özette olması gerekmez.
  2. Özette olup kaynakta geçmeyen sayılar ve tarihler.
     Bunlar uydurma, yanlış aktarma ya da kendi hesabın olabilir; her birine bak.

Sayıları Türkçe (1.250,5) ve İngilizce (1,250.5) biçimde okur, yüzdeyi ve
"12 Mart" gibi gün-ay ikililerini tanır. Yazıyla yazılmış sayıları (iki, on beş)
yalnızca eşleştirmede kullanır. Anlamı kontrol etmez: "15 Mart" iki metinde de
geçip farklı şeylere bağlanmışsa bunu Claude'un kendisi kontrol eder.
Çıkış kodu: iki liste de boşsa 0, değilse 1.
"""
import re
import sys

# Windows konsolunun yerel kodlamasında "→" ve Türkçe karakterler bozulmasın.
for _akis in (sys.stdin, sys.stdout, sys.stderr):
    if hasattr(_akis, "reconfigure"):
        _akis.reconfigure(encoding="utf-8")

AYLAR = ["ocak", "şubat", "mart", "nisan", "mayıs", "haziran", "temmuz",
         "ağustos", "eylül", "ekim", "kasım", "aralık"]

SAYI = re.compile(r"(?<![\w.,])(\d{1,3}(?:[.,]\d{3})+(?:[.,]\d+)?|\d+(?:[.,]\d+)?)(?![\w])")
TARIH = re.compile(r"\b(\d{1,2})\s+(" + "|".join(AYLAR) + r")\w*", re.IGNORECASE)
MADDE_NO = re.compile(r"^\s*\d+[.)]\s", re.MULTILINE)

YAZIYLA = {
    "iki": 2, "üç": 3, "dört": 4, "beş": 5, "altı": 6, "yedi": 7, "sekiz": 8,
    "dokuz": 9, "on": 10, "yirmi": 20, "otuz": 30, "kırk": 40, "elli": 50,
    "altmış": 60, "yetmiş": 70, "seksen": 80, "doksan": 90, "yüz": 100,
    "bin": 1000, "yarım": 0.5, "çeyrek": 0.25,
}


def kucuk(s):
    return s.replace("I", "ı").replace("İ", "i").lower()


def olasi_degerler(tok):
    """Bir sayı yazımının Türkçe ve İngilizce okunuşlarındaki değerleri."""
    sonuc = set()
    for binlik, ondalik in ((".", ","), (",", ".")):
        t = tok.replace(binlik, "").replace(ondalik, ".")
        try:
            sonuc.add(round(float(t), 6))
        except ValueError:
            pass
    return sonuc


def sayilar(metin, madde_atla=False):
    """[(ham, değerler, bağlam)] döndürür."""
    atlanacak = set()
    if madde_atla:
        for m in MADDE_NO.finditer(metin):
            atlanacak.add(m.end() - 1)
    out = []
    for m in SAYI.finditer(metin):
        if madde_atla and any(m.start() <= a < m.end() + 2 for a in atlanacak):
            continue
        bas, son = max(0, m.start() - 35), min(len(metin), m.end() + 35)
        baglam = " ".join(metin[bas:son].split())
        out.append((m.group(1), olasi_degerler(m.group(1)), baglam))
    return out


def tarihler(metin):
    return {(int(g), kucuk(a)[:3]): f"{g} {a}" for g, a in TARIH.findall(metin)}


def yaziyla_degerler(metin):
    kelimeler = re.findall(r"\w+", kucuk(metin))
    return {float(YAZIYLA[k]) for k in kelimeler if k in YAZIYLA}


def main():
    if len(sys.argv) != 3:
        print(__doc__)
        sys.exit(2)
    with open(sys.argv[1], encoding="utf-8") as f:
        kaynak = f.read()
    with open(sys.argv[2], encoding="utf-8") as f:
        ozet = f.read()

    k_say, o_say = sayilar(kaynak), sayilar(ozet, madde_atla=True)
    k_deger = set().union(*(d for _, d, _ in k_say)) if k_say else set()
    o_deger = set().union(*(d for _, d, _ in o_say)) if o_say else set()
    o_deger_genis = o_deger | yaziyla_degerler(ozet)
    k_deger_genis = k_deger | yaziyla_degerler(kaynak)

    eksik, goruldu = [], set()
    for ham, d, baglam in k_say:
        if not (d & o_deger_genis) and ham not in goruldu:
            goruldu.add(ham)
            eksik.append((ham, baglam))

    fazla, goruldu = [], set()
    for ham, d, baglam in o_say:
        if not (d & k_deger_genis) and ham not in goruldu:
            goruldu.add(ham)
            fazla.append((ham, baglam))

    k_tar, o_tar = tarihler(kaynak), tarihler(ozet)
    eksik_tar = [v for k, v in k_tar.items() if k not in o_tar]
    fazla_tar = [v for k, v in o_tar.items() if k not in k_tar]

    print(f"Kaynakta {len(k_say)} sayı, özette {len(o_say)} sayı bulundu.\n")
    print("1. Kaynakta var, özette yok:")
    if not eksik and not eksik_tar:
        print("   yok")
    for ham, b in eksik:
        print(f"   {ham:>12}  …{b}…")
    for t in eksik_tar:
        print(f"   {'tarih':>12}  {t}")
    print("\n2. Özette var, kaynakta yok:")
    if not fazla and not fazla_tar:
        print("   yok")
    for ham, b in fazla:
        print(f"   {ham:>12}  …{b}…")
    for t in fazla_tar:
        print(f"   {'tarih':>12}  {t}")

    sys.exit(1 if (eksik or fazla or eksik_tar or fazla_tar) else 0)


if __name__ == "__main__":
    main()
