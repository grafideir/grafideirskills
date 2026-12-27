#!/usr/bin/env python3
"""Adım Adım Düşün: kesin hesap ve tarih yardımcısı.

Kullanım:
  python3 hesap.py "1250 * 1.2 * (1 - 0.15)"     ifadeyi tam kesirle hesaplar
  python3 hesap.py gun 2026-03-01 2026-04-15     iki tarih arasındaki gün sayısı
  python3 hesap.py ekle 2026-03-01 45            tarihe gün ekler (eksi sayı çıkarır)

İfadede kullanılabilenler: + - * / // % ** ( ), ondalık sayılar (1.5 ya da 1,5),
yüzde işareti (20% = 0.2). Ondalık sayılar tam kesre çevrilir, bu yüzden
0.1 + 0.2 tam olarak 0.3 çıkar. Yalnızca aritmetik çalışır; başka kod çalıştırmaz.
"""
import ast
import datetime as dt
import operator
import re
import sys
from fractions import Fraction

# Windows konsolunun yerel kodlamasında "→" ve Türkçe karakterler bozulmasın.
for _akis in (sys.stdin, sys.stdout, sys.stderr):
    if hasattr(_akis, "reconfigure"):
        _akis.reconfigure(encoding="utf-8")

GUNLER = ["Pazartesi", "Salı", "Çarşamba", "Perşembe", "Cuma", "Cumartesi", "Pazar"]

OPS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
}


YAKLASIK = [False]


def _hesapla(dugum):
    if isinstance(dugum, ast.Expression):
        return _hesapla(dugum.body)
    if isinstance(dugum, ast.Constant) and isinstance(dugum.value, (int, float)):
        return Fraction(str(dugum.value))
    if (isinstance(dugum, ast.Call) and isinstance(dugum.func, ast.Name) and dugum.func.id == "Fraction"
            and len(dugum.args) == 1 and not dugum.keywords
            and isinstance(dugum.args[0], ast.Constant) and isinstance(dugum.args[0].value, str)):
        return Fraction(dugum.args[0].value)
    if isinstance(dugum, ast.UnaryOp) and isinstance(dugum.op, (ast.USub, ast.UAdd)):
        deger = _hesapla(dugum.operand)
        return -deger if isinstance(dugum.op, ast.USub) else deger
    if isinstance(dugum, ast.BinOp) and type(dugum.op) in OPS:
        sol, sag = _hesapla(dugum.left), _hesapla(dugum.right)
        if isinstance(dugum.op, ast.Pow):
            if sag.denominator != 1:
                YAKLASIK[0] = True
                return Fraction(float(sol) ** float(sag))
            if abs(sag) > 10000:
                raise ValueError("üs çok büyük")
        return OPS[type(dugum.op)](sol, sag)
    raise ValueError("desteklenmeyen ifade: yalnızca sayı ve + - * / // % ** ( ) kullan")


def ifade_hazirla(metin):
    # 1.234,56 gibi Türkçe yazımı ve 1,5 gibi ondalık virgülü noktaya çevir.
    if re.search(r"\d\.\d{3},\d", metin):
        metin = re.sub(r"(?<=\d)\.(?=\d{3}(?!\d))", "", metin)
    metin = re.sub(r"(\d),(\d)", r"\1.\2", metin)
    metin = metin.replace("×", "*").replace("÷", "/").replace("−", "-").replace("^", "**")
    # Ondalıkları kesre çevir: 0.1 -> Fraction('0.1')
    metin = re.sub(r"(\d+\.\d+)", r"Fraction('\1')", metin)
    metin = re.sub(r"(Fraction\('[\d.]+'\)|\d+)\s*%(?!\s*[\d(])", r"(\1/100)", metin)
    return metin


def bicimle(kesir):
    if kesir.denominator == 1:
        return f"{kesir.numerator:,}".replace(",", ".")
    ondalik = f"{float(kesir):,.10f}".rstrip("0").rstrip(".")
    ondalik = ondalik.replace(",", "_").replace(".", ",").replace("_", ".")
    if len(str(kesir.denominator)) > 12:
        return f"{ondalik}  (tam kesir çok uzun, gösterilmedi)"
    return f"{ondalik}  (tam kesir: {kesir.numerator}/{kesir.denominator})"


def ifade(metin):
    agac = ast.parse(ifade_hazirla(metin), mode="eval")
    sonuc = _hesapla(agac)
    if YAKLASIK[0]:
        print(f"{metin} ≈ {float(sonuc):.10g}  (kesirli üs: sonuç yaklaşık)")
    else:
        print(f"{metin} = {bicimle(sonuc)}")


def tarih(metin):
    return dt.date.fromisoformat(metin)


def gun(bas, bit):
    a, b = tarih(bas), tarih(bit)
    fark = (b - a).days
    is_gunu = sum(1 for i in range(1, abs(fark) + 1)
                  if (min(a, b) + dt.timedelta(days=i)).weekday() < 5)
    print(f"{a} ({GUNLER[a.weekday()]}) → {b} ({GUNLER[b.weekday()]})")
    print(f"Fark: {fark} gün (gece sayısı; başlangıç sayılmaz, bitiş sayılır)")
    print(f"İki uç da sayılırsa: {abs(fark) + 1} gün")
    print(f"Aradaki hafta içi günler (başlangıç hariç, bitiş dahil; resmî tatiller düşülmedi): {is_gunu}")


def ekle(bas, n):
    a = tarih(bas)
    b = a + dt.timedelta(days=int(n))
    print(f"{a} ({GUNLER[a.weekday()]}) + {n} gün = {b} ({GUNLER[b.weekday()]})")


def main(argv):
    if len(argv) < 2 or argv[1] in ("-h", "--help"):
        print(__doc__)
        return 0
    try:
        if argv[1] == "gun" and len(argv) == 4:
            gun(argv[2], argv[3])
        elif argv[1] == "ekle" and len(argv) == 4:
            ekle(argv[2], argv[3])
        else:
            ifade(" ".join(argv[1:]))
    except ZeroDivisionError:
        print("Hata: sıfıra bölme", file=sys.stderr)
        return 1
    except (ValueError, SyntaxError, TypeError, OverflowError) as hata:
        print(f"Hata: {hata}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
