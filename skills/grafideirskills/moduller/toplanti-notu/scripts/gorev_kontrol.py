#!/usr/bin/env python3
"""Toplantı notu çıktısını kaynak nota göre kontrol eder.

Kullanım:
    python3 gorev_kontrol.py kaynak.txt cikti.md
    python3 gorev_kontrol.py cikti.md            # yalnızca görev tablosu kontrolü

Bulduğu şeyler:
  - Görev tablosunda sorumlusu ya da tarihi boş / "belirlenmedi" olan satırlar
  - Göreli tarih ("cuma", "haftaya", "yarın", "ay sonu") içeren tarih hücreleri
  - Belirsiz fiilli görevler ("bakılacak", "ilgilenilecek", "takip edilecek")
  - Birden fazla sorumlu ya da "ekip", "herkes" gibi sorumlular
  - Çıktıda geçip kaynakta geçmeyen sayılar (kaynak verildiyse)

Bu betik karar vermez; şüpheli satırları listeler. Her uyarıya bakıp
düzeltilmesi mi, yoksa "Netleştirilmesi gerekenler"e mi yazılması gerektiğine
sen karar verirsin. Çıkış kodu: uyarı yoksa 0, varsa 1.
"""
import re
import sys
import unicodedata

# Windows konsolunun yerel kodlamasında "→" ve Türkçe karakterler bozulmasın.
for _akis in (sys.stdin, sys.stdout, sys.stderr):
    if hasattr(_akis, "reconfigure"):
        _akis.reconfigure(encoding="utf-8")


def kucuk(s):
    # Türkçe I/İ doğru küçülsün
    return s.replace("I", "ı").replace("İ", "i").lower()


GOREV_BASLIK = {"görev", "gorev", "iş", "is", "task", "action", "aksiyon"}
SORUMLU_BASLIK = {"sorumlu", "kim", "owner", "assignee", "who"}
TARIH_BASLIK = {"tarih", "son tarih", "ne zaman", "due", "deadline", "date", "when"}

BOS = {"", "-", "—", "–", "?", "belirlenmedi", "belirtilmedi", "yok", "tbd",
       "bilinmiyor", "n/a", "none", "not set", "unassigned"}

GORELI = [
    "bugün", "yarın", "öbür gün", "haftaya", "gelecek hafta", "önümüzdeki hafta",
    "bu hafta", "hafta sonu", "hafta içi", "ay sonu", "ay başı", "gelecek ay",
    "pazartesi", "salı", "çarşamba", "perşembe", "cuma", "cumartesi", "pazar",
    "en kısa sürede", "asap", "yakında", "sonra", "today", "tomorrow",
    "next week", "this week", "end of month", "monday", "tuesday", "wednesday",
    "thursday", "friday", "soon",
]

BELIRSIZ_FIIL = [
    "bakılacak", "bakacak", "ilgilenilecek", "ilgilenecek", "takip edilecek",
    "takip edecek", "değerlendirilecek", "değerlendirecek", "netleştirilecek",
    "konuşulacak", "düşünülecek", "gözden geçirilecek", "ele alınacak",
    "look into", "follow up", "check on", "handle",
]

COKLU = [" ve ", ",", "/", "&", " + ", " ile ", " and "]
GRUP = ["ekip", "herkes", "hepimiz", "tüm ekip", "biz", "team", "everyone", "all"]


def tablo_satirlari(metin):
    """Markdown tablolarını (başlık, satırlar) olarak döndürür."""
    tablolar = []
    satirlar = metin.splitlines()
    i = 0
    while i < len(satirlar):
        s = satirlar[i].strip()
        if s.startswith("|") and i + 1 < len(satirlar) and re.match(r"^\|?\s*:?-{2,}", satirlar[i + 1].strip()):
            baslik = [kucuk(h.strip()) for h in s.strip("|").split("|")]
            govde = []
            i += 2
            while i < len(satirlar) and satirlar[i].strip().startswith("|"):
                govde.append([h.strip() for h in satirlar[i].strip().strip("|").split("|")])
                i += 1
            tablolar.append((baslik, govde))
        else:
            i += 1
    return tablolar


def sutun(baslik, adlar):
    for j, h in enumerate(baslik):
        if h in adlar or any(h.startswith(a) for a in adlar):
            return j
    return None


def gorev_kontrol(cikti):
    uyarilar = []
    bulundu = False
    for baslik, govde in tablo_satirlari(cikti):
        g, s, t = sutun(baslik, GOREV_BASLIK), sutun(baslik, SORUMLU_BASLIK), sutun(baslik, TARIH_BASLIK)
        if g is None or (s is None and t is None):
            continue
        bulundu = True
        for n, satir in enumerate(govde, 1):
            def hucre(j):
                return satir[j] if j is not None and j < len(satir) else ""
            gorev, sorumlu, tarih = hucre(g), hucre(s), hucre(t)
            etiket = f"Görev satırı {n} ({gorev[:50]})"
            gk, sk, tk = kucuk(gorev), kucuk(sorumlu).strip(" *_"), kucuk(tarih).strip(" *_")
            if s is not None and (sk in BOS or sk.startswith("belirlen")):
                uyarilar.append(f"{etiket}: sorumlu yok. Notta gerçekten yoksa 'Netleştirilmesi gerekenler'e yaz.")
            if t is not None and (tk in BOS or tk.startswith("belirtil")):
                uyarilar.append(f"{etiket}: tarih yok. Notta gerçekten yoksa 'Netleştirilmesi gerekenler'e yaz.")
            # "18 Aralık Cuma" gibi gün adı taşıyan mutlak tarihler göreli sayılmaz
            mutlak = re.search(r"\d", tk) and not re.search(r"\d+\s*(gün|hafta|ay)\b", tk)
            for k in ([] if mutlak else GORELI):
                if re.search(r"(?<!\w)" + re.escape(k) + r"(?!\w)", tk):
                    uyarilar.append(f"{etiket}: tarih göreli ('{k}'). Toplantı tarihi biliniyorsa gerçek tarihe çevir.")
                    break
            for k in BELIRSIZ_FIIL:
                if k in gk:
                    uyarilar.append(f"{etiket}: belirsiz fiil ('{k}'). Bitince 'bitti' denebilecek bir işe çevir.")
                    break
            if sk and sk not in BOS:
                if any(k in f" {sk} " for k in COKLU):
                    uyarilar.append(f"{etiket}: birden fazla sorumlu ('{sorumlu}'). Teke indir ya da sor.")
                elif any(re.search(r"(?<!\w)" + re.escape(k) + r"(?!\w)", sk) for k in GRUP):
                    uyarilar.append(f"{etiket}: sorumlu bir grup ('{sorumlu}'). Tek kişi olmalı.")
    if not bulundu:
        uyarilar.append("Görev tablosu bulunamadı (Görev | Sorumlu | Tarih başlıklı). Görevler liste halindeyse elle kontrol et.")
    return uyarilar


SAYI = re.compile(r"(?<![\w.,])(\d+(?:[.,]\d+)*)\s*(%|bin|milyon|milyar)?", re.IGNORECASE)


def normal(sayi):
    return sayi.replace(".", "").replace(",", "")


def sayi_kontrol(kaynak, cikti):
    kaynak_sayilar = {normal(m.group(1)) for m in SAYI.finditer(kaynak)}
    uyarilar = []
    gorulen = set()
    for satir in cikti.splitlines():
        temiz = re.sub(r"^\s*(\d+[.)]|\|\s*\d+\s*\|)", "", satir)  # liste ve tablo numaraları
        temiz = re.sub(r"^#+.*", "", temiz) if temiz.lstrip().startswith("#") else temiz
        for m in SAYI.finditer(temiz):
            n = normal(m.group(1))
            if n not in kaynak_sayilar and n not in gorulen:
                gorulen.add(n)
                uyarilar.append(
                    f"'{m.group(0).strip()}' kaynakta yok. Göreli tarih çevirisi ya da senin hesabınsa doğru olduğundan emin ol; değilse sil.")
    return uyarilar


def oku(yol):
    with open(yol, encoding="utf-8") as f:
        return unicodedata.normalize("NFC", f.read())


def main(argv):
    if len(argv) not in (2, 3):
        print(__doc__)
        return 2
    if len(argv) == 3:
        kaynak, cikti = oku(argv[1]), oku(argv[2])
    else:
        kaynak, cikti = None, oku(argv[1])
    uyarilar = gorev_kontrol(cikti)
    if kaynak is not None:
        uyarilar += sayi_kontrol(kaynak, cikti)
    if not uyarilar:
        print("Uyarı yok.")
        return 0
    for u in uyarilar:
        print("- " + u)
    print(f"\n{len(uyarilar)} uyarı.")
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
