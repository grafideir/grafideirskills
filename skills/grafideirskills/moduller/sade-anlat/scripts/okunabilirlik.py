#!/usr/bin/env python3
"""Türkçe bir metnin ne kadar kolay okunduğunu ölçer.

Kullanım:
    python3 okunabilirlik.py sade.txt              # tek metin
    python3 okunabilirlik.py sade.txt kaynak.txt   # sade metin + kaynak
    python3 okunabilirlik.py -                     # standart girdiden oku

Verdikleri:
  - Ateşman okunabilirlik puanı (1975, Türkçe için uyarlanmış Flesch formülü):
        198,825 - 40,175 x (hece / kelime) - 2,610 x (kelime / cümle)
    90 ve üstü çok kolay, 70-89 kolay, 50-69 orta, 30-49 zor, 30 altı çok zor.
  - Ortalama cümle uzunluğu ve 25 kelimeyi geçen cümleler.
  - Metinde kalan ağır, eski ya da resmî kalıp kelimeler (işbu, müteakip,
    -mekte olup, ...). Her biri sade bir karşılık için bir işarettir; terim
    bilerek korunmuş ve açıklanmışsa sorun değildir.
  - Kaynak verildiyse: kaynakta geçip sade metinde geçmeyen rakamlar.
    Sadeleştirmede rakam atılmaz; listelenen her birine bak.

Puan yalnızca kelime ve cümle uzunluğuna bakar, anlama bakmaz. Kısa ama
yanlış bir metin de yüksek puan alır. Anlamı Claude kendisi kontrol eder.
Çıkış kodu: uzun cümle, ağır kelime ya da eksik rakam yoksa 0, varsa 1.
"""
import re
import sys

# Windows konsolunun yerel kodlamasında "→" ve Türkçe karakterler bozulmasın.
for _akis in (sys.stdin, sys.stdout, sys.stderr):
    if hasattr(_akis, "reconfigure"):
        _akis.reconfigure(encoding="utf-8")

UNLU = set("aeıioöuüâîûAEIİOÖUÜÂÎÛ")
UZUN_CUMLE = 25

# Kelime başı (kök) eşleşmesi. Küçük harfle.
AGIR = [
    "işbu", "mezkûr", "mezkur", "müteakip", "akabinde", "mütevellit", "hasebiyle",
    "binaen", "istinaden", "tebellüğ", "tanzim", "ibraz", "tevdi", "ikmal",
    "tediye", "ihdas", "ihtiva", "muhtelif", "mütemadiyen", "hâlihazır",
    "halihazır", "keyfiyet", "zikredil", "mukabil", "nezdinde", "marifetiyle",
    "hususu", "müracaat", "akit", "akdin", "mukavele", "temerrüt",
    "temerrüd", "feragat", "muvafakat", "münferiden", "bilcümle", "müddei",
    "tensip", "ikame", "haiz", "mütedair", "müstakil", "mahfuz", "zarfında",
    "tahtında", "elzem", "mütekabil", "vazıh", "sarih", "bilahare",
    "arz eder", "rica olunur", "gereğinin",
]
KALIP = [
    (re.compile(r"\w+(?:mekte|makta)\s+olup", re.I), "-mekte olup"),
    (re.compile(r"\w+(?:ması|mesi)\s+(?:gerekmektedir|icap etmektedir)", re.I), "-mesi gerekmektedir"),
    (re.compile(r"\bolup\b,?", re.I), "olup"),
    (re.compile(r"\w+(?:dığı|diği|duğu|düğü|tığı|tiği|tuğu|tüğü)\s+anlaşılmış", re.I), "-dığı anlaşılmış"),
]

SAYI = re.compile(r"(?<![\w])(\d{1,3}(?:[.,]\d{3})+(?:[.,]\d+)?|\d+(?:[.,]\d+)?)(?![\w])")


def oku(yol):
    if yol == "-":
        return sys.stdin.read()
    with open(yol, encoding="utf-8") as f:
        return f.read()


def cumleler(metin):
    metin = re.sub(r"^\s*(?:[-*>#]+|\d+[.)])\s*", "", metin, flags=re.M)
    # Sayı içindeki noktayı (1.250, 3.5) cümle sonu sayma.
    korunan = re.sub(r"(\d)\.(\d)", r"\1§\2", metin)
    # Cümle sonu: noktalama + boşluk + büyük harf ya da tırnak/parantez/yıldız.
    # "28. maddesinde" gibi sıra sayılarını bölmez.
    parcalar = re.split(r"(?<=[.!?…])\s+(?=[A-ZÇĞİÖŞÜÂÎÛ\"“'(*\d])|\n\s*\n|\n(?=\S)", korunan)
    out = []
    for p in parcalar:
        p = p.replace("§", ".").strip()
        if kelimeler(p):
            out.append(p)
    return out


def kelimeler(metin):
    return re.findall(r"[^\W\d_]+(?:['’][^\W\d_]+)?|\d+(?:[.,]\d+)*", metin)


def hece(kelime):
    if kelime[0].isdigit():
        return max(1, len(kelime))  # kaba yaklaşım
    return max(1, sum(1 for c in kelime if c in UNLU))


def kucuk(s):
    return s.replace("I", "ı").replace("İ", "i").lower()


def sayilar(metin):
    out = set()
    for m in SAYI.finditer(metin):
        s = m.group(1)
        out.add(re.sub(r"[.,]", "", s) if re.fullmatch(r"\d{1,3}(?:[.,]\d{3})+", s) else s.replace(",", "."))
    return out


def degerlendir(puan):
    if puan >= 90:
        return "çok kolay"
    if puan >= 70:
        return "kolay"
    if puan >= 50:
        return "orta"
    if puan >= 30:
        return "zor"
    return "çok zor"


def analiz(metin):
    cs = cumleler(metin)
    ks = kelimeler(metin)
    if not cs or not ks:
        return None
    h = sum(hece(k) for k in ks)
    puan = 198.825 - 40.175 * (h / len(ks)) - 2.610 * (len(ks) / len(cs))
    uzun = [(len(kelimeler(c)), c) for c in cs if len(kelimeler(c)) > UZUN_CUMLE]
    kmetin = kucuk(metin)
    bulunan = {}
    for kok in AGIR:
        n = len(re.findall(r"(?<![^\W\d_])" + re.escape(kok), kmetin))
        if n:
            bulunan[kok] = n
    for rx, ad in KALIP:
        n = len(rx.findall(kmetin))
        if n:
            bulunan[ad] = bulunan.get(ad, 0) + n
    return {
        "cumle": len(cs), "kelime": len(ks), "hece_kelime": h / len(ks),
        "kelime_cumle": len(ks) / len(cs), "puan": puan, "uzun": uzun,
        "agir": bulunan,
    }


def yazdir(baslik, a):
    print(f"== {baslik} ==")
    print(f"Ateşman puanı: {a['puan']:.1f} ({degerlendir(a['puan'])})")
    print(f"{a['cumle']} cümle, {a['kelime']} kelime; cümle başına {a['kelime_cumle']:.1f} kelime, "
          f"kelime başına {a['hece_kelime']:.2f} hece")
    if a["uzun"]:
        print(f"{UZUN_CUMLE} kelimeyi geçen cümleler ({len(a['uzun'])}):")
        for n, c in a["uzun"]:
            print(f"  [{n}] {c[:120]}{'…' if len(c) > 120 else ''}")
    if a["agir"]:
        print("Ağır/resmî kelime ve kalıplar: " + ", ".join(f"{k} ({v})" for k, v in sorted(a["agir"].items())))
    print()


def main(argv):
    if len(argv) < 2 or argv[1] in ("-h", "--help"):
        print(__doc__)
        return 2
    sade = oku(argv[1])
    a = analiz(sade)
    if a is None:
        print("Metin boş.")
        return 2
    sorun = bool(a["uzun"] or a["agir"])
    if len(argv) > 2:
        kaynak = oku(argv[2])
        k = analiz(kaynak)
        if k:
            yazdir("Kaynak", k)
        yazdir("Sade metin", a)
        if k:
            print(f"Puan farkı: {a['puan'] - k['puan']:+.1f}; cümle uzunluğu "
                  f"{k['kelime_cumle']:.1f} → {a['kelime_cumle']:.1f}; kelime sayısı {k['kelime']} → {a['kelime']}")
        eksik = sorted(sayilar(kaynak) - sayilar(sade), key=lambda s: float(s) if re.fullmatch(r"\d+(?:\.\d+)?", s) else 0)
        if eksik:
            sorun = True
            print("Kaynakta olup sade metinde geçmeyen rakamlar: " + ", ".join(eksik))
            print("  (Madde numarası ya da bilerek yazıya çevrilmiş olabilir; her birine bak.)")
        else:
            print("Kaynaktaki bütün rakamlar sade metinde de geçiyor.")
    else:
        yazdir("Metin", a)
    return 1 if sorun else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
