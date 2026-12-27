#!/usr/bin/env python3
"""Veri yorumlarken sık gereken hesaplar. Yalnızca Python standart kütüphanesi.

Komutlar:
  degisim ESKI YENI [--oran]   Yüzde değişim ve mutlak fark. --oran: değerler
                               yüzde ise yüzde puan farkını da verir.
  reel NOMINAL ENFLASYON       Nominal artış (%) ve enflasyondan (%) reel değişim.
  cagr BASLANGIC BITIS YIL     Yıllık bileşik büyüme oranı.
  ozet SAYI [SAYI ...]         n, toplam, ortalama, medyan, en küçük/büyük,
                               standart sapma; ortalama ile medyan ayrışıyorsa uyarır.
  agirlikli DEGER:AGIRLIK ...  Ağırlıklı ortalama (ör. oran:kişi sayısı).
  oran-hata X N                X/N oranı, %95 hata payı ve Wilson aralığı.
  ab X1 N1 X2 N2               İki oranı karşılaştırır (A/B testi, iki grup):
                               fark (yüzde puan), göreli fark, z, p değeri,
                               farkın %95 güven aralığı.

Sayılar Türkçe (1.250,5) ya da İngilizce (1250.5) yazılabilir. Yüzdeler
yüzde olarak girilir: %4,25 için 4,25.

Örnekler:
  python3 hesap.py degisim 2 3 --oran
  python3 hesap.py reel 40 45
  python3 hesap.py ab 20 1000 30 1000
"""
import argparse
import math
import re
import statistics
import sys

# Windows konsolunun yerel kodlamasında "→" ve Türkçe karakterler bozulmasın.
for _akis in (sys.stdin, sys.stdout, sys.stderr):
    if hasattr(_akis, "reconfigure"):
        _akis.reconfigure(encoding="utf-8")


def sayi(s):
    """Türkçe ya da İngilizce biçimli sayıyı float'a çevirir."""
    t = str(s).strip().replace(" ", "").replace("%", "").replace("₺", "")
    if "," in t and "." in t:
        if t.rfind(",") > t.rfind("."):
            t = t.replace(".", "").replace(",", ".")
        else:
            t = t.replace(",", "")
    elif "," in t:
        t = t.replace(",", ".")
    elif re.fullmatch(r"-?\d{1,3}(\.\d{3})+", t):
        t = t.replace(".", "")
    try:
        return float(t)
    except ValueError:
        raise argparse.ArgumentTypeError(f"sayı okunamadı: {s!r}")


def yaz(x, basamak=2):
    """Sayıyı Türkçe biçimde yazar: 1.234,56"""
    if x is None or (isinstance(x, float) and (math.isnan(x) or math.isinf(x))):
        return "tanımsız"
    metin = f"{x:,.{basamak}f}"
    metin = metin.replace(",", "_").replace(".", ",").replace("_", ".")
    if basamak and "," in metin:
        metin = metin.rstrip("0").rstrip(",")
    return metin


def yuzde(x, basamak=1):
    """Yüzdeyi işaretiyle yazar: -%3,4, %12"""
    return ("-%" if x < 0 else "%") + yaz(abs(x), basamak)


def p_yaz(p):
    if math.isnan(p):
        return "tanımsız"
    return "< 0,001" if p < 0.001 else "= " + yaz(p, 3)


def normal_p_iki_yonlu(z):
    return math.erfc(abs(z) / math.sqrt(2))


Z95 = 1.959963984540054


def k_degisim(a):
    eski, yeni = a.eski, a.yeni
    fark = yeni - eski
    print(f"Mutlak fark: {yaz(fark)}")
    if eski == 0:
        print("Yüzde değişim: tanımsız (eski değer 0). Mutlak farkı kullan.")
    else:
        oran = fark / abs(eski) * 100
        print(f"Yüzde değişim: {yuzde(oran)}")
        if not a.oran and abs(eski) < 20 and abs(oran) >= 50:
            print("Uyarı: taban küçük. Göreli değişimi mutlak sayıyla birlikte ver.")
    if a.oran:
        print(f"Yüzde puan farkı: {yaz(fark)} yüzde puan "
              f"(%{yaz(eski)} → %{yaz(yeni)})")


def k_reel(a):
    reel = ((1 + a.nominal / 100) / (1 + a.enflasyon / 100) - 1) * 100
    yon = "artış" if reel > 0 else "düşüş" if reel < 0 else "değişim yok"
    print(f"Reel değişim: {yuzde(reel)} ({yon})")
    print(f"Basit çıkarma ({yaz(a.nominal, 1)} - {yaz(a.enflasyon, 1)}) "
          f"= {yaz(a.nominal - a.enflasyon, 1)}; yüksek oranlarda yanıltır, "
          "doğru olan yukarıdaki.")


def k_cagr(a):
    if a.baslangic <= 0 or a.bitis <= 0 or a.yil <= 0:
        print("Hata: başlangıç, bitiş ve yıl pozitif olmalı.")
        sys.exit(2)
    oran = ((a.bitis / a.baslangic) ** (1 / a.yil) - 1) * 100
    toplam = (a.bitis / a.baslangic - 1) * 100
    print(f"Toplam değişim: {yuzde(toplam)}")
    print(f"Yıllık bileşik büyüme: {yuzde(oran, 2)} ({yaz(a.yil)} yıl)")


def k_ozet(a):
    v = a.sayilar
    n = len(v)
    ort = statistics.fmean(v)
    med = statistics.median(v)
    print(f"n: {n}")
    print(f"Toplam: {yaz(sum(v))}")
    print(f"Ortalama: {yaz(ort)}")
    print(f"Medyan: {yaz(med)}")
    print(f"En küçük / en büyük: {yaz(min(v))} / {yaz(max(v))}")
    if n > 1:
        print(f"Standart sapma (örneklem): {yaz(statistics.stdev(v))}")
    if med != 0 and abs(ort - med) / abs(med) > 0.1:
        print("Uyarı: ortalama medyandan %10'dan fazla farklı; dağılım çarpık "
              "ya da uç değer var. Medyanı da ver.")
    if n < 30:
        print("Not: gözlem sayısı 30'un altında; genelleme yaparken dikkat.")


def k_agirlikli(a):
    toplam_agirlik = 0.0
    toplam = 0.0
    duz = []
    for parca in a.ciftler:
        if ":" not in parca:
            print(f"Hata: '{parca}' DEGER:AGIRLIK biçiminde değil.")
            sys.exit(2)
        d, w = parca.split(":", 1)
        d, w = sayi(d), sayi(w)
        toplam += d * w
        toplam_agirlik += w
        duz.append(d)
    if toplam_agirlik == 0:
        print("Hata: ağırlıkların toplamı 0.")
        sys.exit(2)
    print(f"Ağırlıklı ortalama: {yaz(toplam / toplam_agirlik)}")
    print(f"Düz ortalama (ağırlıksız, genelde yanlış): {yaz(statistics.fmean(duz))}")
    print(f"Toplam ağırlık: {yaz(toplam_agirlik)}")


def wilson(x, n, z=Z95):
    p = x / n
    payda = 1 + z * z / n
    merkez = (p + z * z / (2 * n)) / payda
    yari = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / payda
    return merkez - yari, merkez + yari


def k_oran_hata(a):
    x, n = a.x, a.n
    if n <= 0 or x < 0 or x > n:
        print("Hata: 0 <= X <= N ve N > 0 olmalı.")
        sys.exit(2)
    p = x / n
    hp = Z95 * math.sqrt(p * (1 - p) / n) * 100
    alt, ust = wilson(x, n)
    print(f"Oran: %{yaz(p * 100, 1)} ({yaz(x, 0)}/{yaz(n, 0)})")
    print(f"%95 hata payı: ±{yaz(hp, 1)} yüzde puan")
    print(f"%95 Wilson aralığı: %{yaz(alt * 100, 1)} – %{yaz(ust * 100, 1)}")
    if alt < 0.5 < ust:
        print("Not: aralık %50'yi içeriyor; 'çoğunluk' ya da 'azınlık' denemez.")
    print("Bu hesap rastgele örneklem varsayar. Gönüllü ya da seçilmiş "
          "örneklemde gerçek hata bundan büyüktür.")


def k_ab(a):
    x1, n1, x2, n2 = a.x1, a.n1, a.x2, a.n2
    if min(n1, n2) <= 0 or not (0 <= x1 <= n1 and 0 <= x2 <= n2):
        print("Hata: 0 <= X <= N ve N > 0 olmalı.")
        sys.exit(2)
    p1, p2 = x1 / n1, x2 / n2
    fark = p2 - p1
    havuz = (x1 + x2) / (n1 + n2)
    se0 = math.sqrt(havuz * (1 - havuz) * (1 / n1 + 1 / n2))
    z = fark / se0 if se0 > 0 else float("nan")
    p = normal_p_iki_yonlu(z) if se0 > 0 else float("nan")
    se = math.sqrt(p1 * (1 - p1) / n1 + p2 * (1 - p2) / n2)
    alt, ust = fark - Z95 * se, fark + Z95 * se
    print(f"A: %{yaz(p1 * 100, 2)} ({yaz(x1, 0)}/{yaz(n1, 0)})")
    print(f"B: %{yaz(p2 * 100, 2)} ({yaz(x2, 0)}/{yaz(n2, 0)})")
    print(f"Fark (B - A): {yaz(fark * 100, 2)} yüzde puan")
    if p1 > 0:
        print(f"Göreli fark: {yuzde(fark / p1 * 100)}")
    print(f"z = {yaz(z, 2)}, p {p_yaz(p)} (iki yönlü)")
    print(f"Farkın %95 güven aralığı: {yaz(alt * 100, 2)} ile "
          f"{yaz(ust * 100, 2)} yüzde puan")
    if math.isnan(p):
        pass
    elif p < 0.05:
        print("Yorum: fark %5 düzeyinde istatistiksel olarak anlamlı. "
              "Farkın büyüklüğünün iş açısından önemli olup olmadığına ayrıca bak.")
    else:
        print("Yorum: fark tesadüfle açıklanabilir (p >= 0,05). "
              "'B daha iyi' denemez; daha fazla veri gerekir.")
    if min(x1, x2, n1 - x1, n2 - x2) < 10:
        print("Uyarı: bazı hücrelerde 10'dan az gözlem var; yaklaşık test "
              "güvenilmez olabilir.")


def main():
    ap = argparse.ArgumentParser(
        description="Veri yorumlarken sık gereken hesaplar.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__.split("Örnekler:")[1] if "Örnekler:" in __doc__ else None)
    alt = ap.add_subparsers(dest="komut", required=True)

    s = alt.add_parser("degisim", help="yüzde değişim ve mutlak fark")
    s.add_argument("eski", type=sayi)
    s.add_argument("yeni", type=sayi)
    s.add_argument("--oran", action="store_true",
                   help="değerler yüzde ise yüzde puan farkını da ver")
    s.set_defaults(f=k_degisim)

    s = alt.add_parser("reel", help="nominal artış ve enflasyondan reel değişim")
    s.add_argument("nominal", type=sayi, help="nominal artış, %%")
    s.add_argument("enflasyon", type=sayi, help="enflasyon, %%")
    s.set_defaults(f=k_reel)

    s = alt.add_parser("cagr", help="yıllık bileşik büyüme")
    s.add_argument("baslangic", type=sayi)
    s.add_argument("bitis", type=sayi)
    s.add_argument("yil", type=sayi)
    s.set_defaults(f=k_cagr)

    s = alt.add_parser("ozet", help="betimsel istatistikler")
    s.add_argument("sayilar", type=sayi, nargs="+")
    s.set_defaults(f=k_ozet)

    s = alt.add_parser("agirlikli", help="ağırlıklı ortalama")
    s.add_argument("ciftler", nargs="+", help="DEGER:AGIRLIK")
    s.set_defaults(f=k_agirlikli)

    s = alt.add_parser("oran-hata", help="bir oranın hata payı")
    s.add_argument("x", type=sayi)
    s.add_argument("n", type=sayi)
    s.set_defaults(f=k_oran_hata)

    s = alt.add_parser("ab", help="iki oranın karşılaştırması")
    for ad in ("x1", "n1", "x2", "n2"):
        s.add_argument(ad, type=sayi)
    s.set_defaults(f=k_ab)

    a = ap.parse_args()
    a.f(a)


if __name__ == "__main__":
    main()
