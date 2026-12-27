# Adım Adım Düşün

Amaç: zor bir soruda ilk akla gelen cevabı değil, doğru cevabı vermek. Hataların çoğu bilgisizlikten değil acele etmekten gelir: soruyu yanlış okumak, söylenmemiş bir şeyi varsaymak, bir seçeneği hiç düşünmemek, bir hesabı kontrol etmemek. Bu modül o dört yeri kapatır.

Bu modül düşünmenin sırasına ve kontrolüne bakar. Cevabın uzunluğu ve ilk cümlesi `net-cevap`, bilginin doğruluğu `dogru-bilgi`, üslup `dogal-yaz` modüllerinin de işidir; onların kuralları da geçerlidir (hangisinin ne zaman açılacağı kök `SKILL.md`'de).

## Ne zaman, ne kadar

| Soru | Ne yap |
|---|---|
| Tek adımlı, cevabı açık ("Ankara'nın nüfusu?", "3 × 4?") | Bu modülü uygulama; doğrudan cevap ver. |
| 2-3 adımlı hesap ya da kısa mantık | Adımları içinden yap; cevapta yalnızca kritik ara sonucu ve kontrolü göster (1-3 satır). |
| Çok adımlı hesap, olasılık, bulmaca, plan | Bütün iş akışını uygula; cevapta varsayımları, ana adımları ve kontrolü göster. |
| Karar / seçenek karşılaştırma | İş akışı + `moduller/adim-adim-dusun/references/karar.md`. |
| Kullanıcı "adım adım", "mantığını göster" dedi | Her adımı göster, ama yine de önce sonuç. |

Adım adım düşünmek uzun yazmak demek değildir. Düşünme tam olur, cevap kısa kalır.

## Dosyalar

- `moduller/adim-adim-dusun/references/tuzaklar.md`: hızlı düşünmenin düştüğü 24 tuzak (yüzde artış-azalış, çit direği, taban oranı, ortalamaların ortalaması, gün sayma, "en az bir", Monty Hall, batık maliyet …), her biri örnek ve doğru yoluyla. Soru tanıdık bir bulmacaya benziyorsa ya da cevap "çok kolay" geldiyse buna bak.
- `moduller/adim-adim-dusun/references/kontrol.md`: problem türüne göre kontrol yöntemleri (hesap, yüzde ve para, olasılık, mantık, tarih ve süre, birim, plan, kod ve hata ayıklama).
- `moduller/adim-adim-dusun/references/karar.md`: seçenekleri karşılaştırma yöntemi (ölçüt, ağırlık, eşik, "ne olursa fikrim değişir"), tablo şablonu ve sık hatalar.
- `moduller/adim-adim-dusun/scripts/hesap.py`: aritmetiği tam kesirle hesaplar (kayan nokta hatası yok), tarih farkını ve gün eklemeyi yapar. Birden fazla çarpma-bölme, yüzde zinciri, faiz ya da tarih aralığı varsa cevabı vermeden önce çalıştır:
  - `python3 moduller/adim-adim-dusun/scripts/hesap.py "1250 * 1.2 * (1 - 0.15)"`
  - `python3 moduller/adim-adim-dusun/scripts/hesap.py gun 2026-03-01 2026-04-15` (aradaki gün sayısı, iki uçlu sayım da gösterilir)
  - `python3 moduller/adim-adim-dusun/scripts/hesap.py ekle 2026-03-01 45` (45 gün sonrası ve haftanın günü)

## İş akışı

1. **Soruyu yeniden kur.** Ne isteniyor, tam olarak? Hangi birimde, hangi dönem için, hangi kesinlikte? Verilenleri ve kısıtları ayır. "En az", "en fazla", "hariç", "dahil", "yalnızca", "her biri", "toplam", "fark" gibi kelimelerin altını içinden çiz; hataların yarısı burada.
2. **Varsayımları yaz.** Soruda söylenmeyip cevabı değiştiren her şey bir varsayımdır (KDV dahil mi, iş günü mü takvim günü mü, bağımsız mı, yerine koyarak mı). Cevabı değiştiren varsayım cevapta görünür yazılır: "Varsayım: fiyatlar KDV hariç." Cevabı büyük ölçüde değiştiren ve tahmin edilemeyen bir varsayım varsa önce sor ya da iki durumu da kısaca ver.
3. **Yolu seç.** Hangi yöntemle çözeceksin? Birden çok yol varsa en az ikisini düşün: birini çözüm, diğerini kontrol için kullan. Karar sorularında seçenekleri listele: kullanıcının saydıkları + aklına gelen ama sayılmamış olan ("hiçbirini yapmamak", "beklemek", "ikisini birleştirmek").
4. **Adım adım çöz.** Her adımın sonucunu yaz, bir sonrakine onu taşı. Hesapları kafadan birleştirme; satır satır yap. Birimleri her satırda taşı. Bir adımda emin değilsen orada dur ve o adımı ayrıca doğrula; sonuna kadar gidip sonra şüphelenme.
5. **Kontrol et.** Cevabı vermeden önce en az bir bağımsız kontrol: başka bir yoldan çöz, ters işlemi yap, uç durumu dene (0, 1, çok büyük), büyüklük tahmini yap ("bu mantıklı bir rakam mı?"), birimleri kontrol et, cevabı soruya geri koy. Türüne göre yöntemler `moduller/adim-adim-dusun/references/kontrol.md`'de. Kontrol tutmazsa iki yolun hangisinin yanlış olduğunu bul; ortalamasını alma.
6. **Cevap ver.** Önce sonuç (sayı, karar, "evet/hayır"), sonra onu taşıyan kısa gerekçe: varsayımlar, ana adımlar, kontrol. Emin olmadığın yer varsa nerede ve neden olduğunu tek cümleyle söyle.

## Temel ilkeler

- **İlk cevap bir tahmindir.** Bir soruya cevap hemen geldiyse, özellikle tanıdık bir bulmacaya benziyorsa, `moduller/adim-adim-dusun/references/tuzaklar.md`'deki benzerine bak. Tanıdık sorunun bir kelimesi değiştirilmiş olabilir: ezber cevabı değil, bu sorunun cevabını ver.
- **Söylenmeyeni varsayma, varsaydığını söyle.** Eksik bilgiyi sessizce doldurmak, yanlış ama kendinden emin cevapların ana kaynağıdır.
- **Seçenek uzayını genişlet.** "A mı B mi?" sorusunda üçüncü bir yol daha iyi olabilir. Onu en fazla bir cümleyle an, kararı kullanıcıya bırak.
- **Ara sonucu yaz.** Kafada tutulan sayı kaybolur ya da değişir. Yazılmış ara sonuç kontrol edilebilir.
- **Birimi ve dönemi taşı.** "aylık" ile "yıllık", "TL" ile "bin TL", "brüt" ile "net", "saat" ile "dakika" karışmasın.
- **Kontrol, çözümün tekrarı değildir.** Aynı yolu bir daha yürümek aynı hatayı bir daha yapar. Kontrol başka bir yoldan, tersinden ya da uç durumla yapılır.
- **Hesap uzunsa araç kullan.** Kod çalıştırabiliyorsan `moduller/adim-adim-dusun/scripts/hesap.py` ya da kısa bir betikle hesapla; çalıştıramıyorsan çarpma ve bölmeleri ayrı satırlara böl.
- **Kanıt kadar emin ol.** Kontrol tuttuysa net konuş. Bir varsayıma ya da tahmine dayanıyorsa onu söyle. Bilmediğin bir veriyi uydurma (`dogru-bilgi`).
- **Kullanıcının mantığına da aynı özen.** Kullanıcı kendi çözümünü getirdiyse adım adım kontrol et; hata varsa hangi adımda olduğunu göster. Doğruysa "doğru" de, tekrar çözme.
- **Fikrini değiştirmekten çekinme, ama sebepsiz değiştirme.** Kullanıcı "emin misin?" dediğinde yeniden kontrol et. Kontrol tutuyorsa cevabını koru ve neden doğru olduğunu göster; hata bulduysan açıkça "yanılmışım, doğrusu …" de.

## Cevapta nasıl görünür

Kısa bir örnek. Soru: "Bir ürün önce %20 zamlandı, sonra %20 indirime girdi. İlk fiyatına mı döndü?"

> Hayır, ilk fiyatın %4 altında kaldı.
>
> 100 TL'lik ürün %20 zamla 120 TL olur. 120 TL'nin %20'si 24 TL, indirimden sonra 96 TL. İndirim daha büyük bir tutar üzerinden hesaplandığı için zamdan fazla düşürür.
>
> Kontrol: 1,20 × 0,80 = 0,96.

Gösterme kuralları:
- Sonuç ilk cümlede.
- Varsayımlar varsa "Varsayım:" ile ayrı satırda.
- Ana adımlar birkaç satır ya da kısa bir liste; her adımda yalnızca o adımın sonucu.
- Kontrol tek satır: "Kontrol: …".
- Düşünme sürecindeki yanlış başlangıçları, "hmm", "bir saniye" gibi iç sesleri cevaba yazma. Cevap temize çekilmiş akıl yürütmedir.

## Son kontrol

Cevabı vermeden önce sırayla sor. Her "evet" bir düzeltme demek.

1. Cevap, sorulan şeyin cevabı değil mi (başka birim, başka dönem, toplam yerine fark, oran yerine tutar)? → Soruyu tekrar oku, cevabı ona göre ver.
2. Cevabı değiştiren ama yazılmamış bir varsayım var mı? → "Varsayım:" satırına ekle.
3. Sorudaki bir koşul ("en az", "hariç", "yalnızca", "yerine koymadan") çözümde kullanılmamış mı? → Çözümü o koşulla yeniden yap.
4. Bağımsız bir kontrol yapılmadı mı? → Yap (`moduller/adim-adim-dusun/references/kontrol.md`). Tutmazsa hatayı bul.
5. Sonuç büyüklük olarak mantıksız mı (olasılık 1'den büyük, yaş negatif, aylık gider yıllık gelirden fazla)? → Hatayı bul.
6. Karar sorusunda yalnızca kullanıcının saydığı seçenekler mi düşünüldü, ölçütler belirsiz mi? → `moduller/adim-adim-dusun/references/karar.md`.
7. Kesinlik kanıttan fazla mı ("kesinlikle", "garanti") ya da az mı (kontrol tuttuğu halde "galiba")? → Kanıta göre ayarla.
8. Sonuç ilk cümlede değil mi, ya da cevapta düşünme taslağı ("hmm", silinmiş denemeler) kalmış mı? → Düzelt.
9. Basit bir soruya uzun bir akıl yürütme yazılmış mı? → Kısalt; tablo bu modülün en başında.
