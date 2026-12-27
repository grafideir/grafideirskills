# Veri Yorumla

Amaç: verinin gerçekten söylediğini söylemek, fazlasını da eksiğini de değil. Kullanıcı genelde bir cümle istiyor: "satışlar arttı mı", "B daha mı iyi", "bu anket ne diyor". O cümle doğru hesaba, doğru karşılaştırmaya ve doğru kesinlik derecesine dayanmalı. Yanlış yorumun iki yönü var: olmayan bir etkiyi görmek (gürültüyü trend sanmak, korelasyonu neden sanmak) ve olan bir şeyi kaçırmak (tablodaki asıl hikâyeyi atlamak). İkisinden de kaçın.

Bu modül yorumun içeriğine bakar: hesap, karşılaştırma, tuzak, kesinlik. Üslup `dogal-yaz`, yazım `turkce-imla`, uzunluk `net-cevap`, bilinmeyen bilgiyle dürüstlük `dogru-bilgi` modülünün de işidir; onların kuralları da geçerlidir (hangisinin ne zaman açılacağı kök `SKILL.md`'de). Grafik çizmek gerekiyorsa grafik skill'i (varsa) ayrıca kullanılır.

## Dosyalar

- `moduller/veri-yorumla/references/hesaplar.md`: yüzde değişim, yüzde puan, reel değişim, yıllık bileşik büyüme, ağırlıklı ortalama, medyan, pay, hata payı ve iki oranın karşılaştırması; formüller ve çözülmüş örneklerle. Hesap yapmadan önce ilgili bölüme bak.
- `moduller/veri-yorumla/references/tuzaklar.md`: 16 yorum tuzağı (her biri için nasıl fark edilir, ne yazılır) ve abartılı dil listesi, önce/sonra örneklerle. Yorumu yazdıktan sonra son kontrolde kullan.
- `moduller/veri-yorumla/scripts/hesap.py`: yukarıdaki hesapları komut satırında yapar (yalnızca Python standart kütüphanesi). Kod çalıştırabiliyorsan hesapları kafadan değil bununla ya da kendi kodunla yap. Kullanım: `python3 moduller/veri-yorumla/scripts/hesap.py --help`.

## İş akışı

1. **Veriyi tanı.** Yorumdan önce şunları bul ve gerekirse cevabın başında bir cümleyle söyle:
   - Ne ölçülüyor ve birimi ne (adet, TL, yüzde, kişi, oran)? Para nominal mi, reel mi; hangi para birimi?
   - Dönem ve sıklık (aylık, yıllık, kümülatif mi?).
   - Kaç gözlem var (n)? Her hücrenin arkasında kaç kişi/işlem var?
   - Kaynak ve nasıl toplandığı (tüm kayıtlar mı, örneklem mi, gönüllü anket mi?).
   - Eksik, sıfır, tutarsız ya da toplamı tutmayan satır var mı? Varsa söyle; sessizce düzeltme.
2. **Soruyu netleştir.** Kullanıcı neyi öğrenmek istiyor: değişim mi, karşılaştırma mı, neden mi, tahmin mi? Soru "neden" ise ve veri yalnızca birlikte hareketi gösteriyorsa bunu baştan bil.
3. **Hesapla.** Karşılaştırmayı doğru tabana göre yap. Kod çalıştırabiliyorsan hesabı kodla yap; çalıştıramıyorsan adımları yaz ve sonucu bir kez daha kontrol et. Hem mutlak hem göreli farkı ver: "%2'den %3'e: 1 yüzde puan, göreli olarak %50 artış."
4. **Tuzaklara bak.** `moduller/veri-yorumla/references/tuzaklar.md`'deki listeden bu veriye uyanları kontrol et. En sık olanlar: küçük taban, küçük örneklem, mevsimsellik, enflasyon, ortalama yerine medyan gereken çarpık dağılım, seçim yanlılığı, alt gruplarda tersine dönen sonuç (Simpson), korelasyonu neden sanmak.
5. **Kesinliği belirle.** Her bulguya bir güven derecesi ver (aşağıda). Fark gürültü içinde kalıyorsa bunu açıkça söyle.
6. **Yaz** (cevabın biçimi), sonra **kontrol et** (son kontrol).

## Kesinlik derecesi ve dili

Bulgunun gücüne uygun fiil seç. Veri güçlüyse çekingen olma, zayıfsa abartma.

| Durum | Kullanılacak dil | Kullanılmayacak |
|---|---|---|
| Fark büyük, örneklem yeterli, karşılaştırma adil | "X arttı", "B daha yüksek" | (yok) |
| Fark var ama örneklem küçük ya da tek dönem | "artmış görünüyor", "B önde ama fark tesadüf olabilir" | "B açıkça daha iyi" |
| Fark hata payı içinde | "anlamlı bir fark yok", "başa baş" | "A önde", "çoğunluk A'yı tercih ediyor" |
| Birlikte hareket var, neden bilinmiyor | "birlikte artıyor", "ilişkili", "… ile bağlantılı olabilir" | "neden oluyor", "sağlıyor", "kanıtlıyor" |
| Veri soruya cevap vermiyor | "bu veri bunu göstermiyor; bunun için … gerekir" | tahmini bulgu gibi yazmak |

Abartılı kelimeler (patlama, çöküş, rekor, dramatik, inanılmaz, uçtu, eridi) yalnızca sayı gerçekten bunu hak ediyorsa ve sayıyla birlikte kullanılır. Varsayılan olarak kullanma.

## Cevabın biçimi

```
**<Ana bulgu, tek cümle, sayıyla.>** <bir cümle: bu ne anlama geliyor / ne kadar güvenilir>

<Destekleyen 2-4 bulgu, her biri sayıyla. Gerekirse küçük tablo.>

**Dikkat:** <yorumu değiştirebilecek 1-3 sınır: örneklem, dönem, eksik veri, karıştırıcı etken>

<Gerekirse: bu veriyle cevaplanamayan kısım ve onu cevaplamak için hangi veri gerekir.>
```

- İlk cümle sonuç. "Tabloyu inceledim", "Verilere bakıldığında" ile başlanmaz.
- Her önemli iddianın yanında sayısı olsun. "Satışlar ciddi arttı" değil, "satışlar %18 arttı (420'den 496'ya)".
- Kullanıcının sorusu "neden" ise ve veri nedeni göstermiyorsa bunu açıkça söyle, sonra olası açıklamaları "olası" diye işaretleyerek ver ve hangisinin nasıl test edileceğini yaz.
- Kullanıcı bir sonuç cümlesi ya da rapor metni istiyorsa onu ayrıca, kullanılmaya hazır biçimde ver.
- Kısa soruya kısa cevap: "Bu %5 artış mı?" sorusuna dört başlık yazılmaz.

## Yorum kuralları

- **Hesabı kontrol et, kullanıcınınkini de.** Kullanıcının ya da kaynağın verdiği yüzde, toplam ya da oran yanlışsa nazikçe düzelt ve doğrusunu göster.
- **Yüzde ile yüzde puanı karıştırma.** Oran %20'den %25'e çıktıysa 5 yüzde puan arttı, göreli olarak %25 arttı. İkisini de yazmak çoğu zaman en açığıdır.
- **Küçük tabanda göreli değişimi tek başına verme.** 2'den 8'e "%300 artış" doğru ama yanıltıcı; mutlak sayıyı da yaz.
- **Doğru dönemle karşılaştır.** Mevsimsel veride (perakende, turizm, enerji, eğitim) ayı önceki aya değil, geçen yılın aynı ayına karşılaştır. Tek ayın değişimini trend sayma.
- **Para için enflasyonu düşün.** Yüksek enflasyon dönemlerinde nominal artış reel düşüş olabilir. Enflasyon verisi elinde yoksa uydurma; "enflasyon %X'in üstündeyse reel olarak düşüş" diye koşul yaz ya da kullanıcıdan iste.
- **Ortalama mı medyan mı.** Maaş, gelir, ev fiyatı, sipariş tutarı, süre gibi çarpık verilerde ortalama birkaç uç değerle yukarı kayar; medyanı da ver. Ortalamaların ortalamasını alma; ağırlıklı ortalama kullan.
- **Örneklem büyüklüğüne bak.** Birkaç düzine gözleme dayanan farkları kesin bulgu gibi yazma. Oranlarda hata payını ya da iki oranın karşılaştırmasını hesapla (`moduller/veri-yorumla/scripts/hesap.py oran-hata`, `moduller/veri-yorumla/scripts/hesap.py ab`).
- **Korelasyon neden değildir.** "X kullananlar daha çok Y yapıyor" verisi, X'in Y'ye yol açtığını göstermez: ters yön, ortak neden ve seçim (kimin X'i seçtiği) de aynı tabloyu üretir. Nedensellik için deney (rastgele atama) ya da en azından önce/sonra karşılaştırması gerekir.
- **Alt gruplara bak.** Toplamdaki fark, grupların karışımı değiştiği için oluşmuş olabilir. Veri gruplara ayrılıyorsa (şube, segment, yaş, ürün) toplam sonucun her grupta da geçerli olup olmadığını kontrol et.
- **Kimin verisi olmadığına bak.** Anket yalnızca cevap verenleri, müşteri verisi yalnızca kalanları, başarı hikâyeleri yalnızca başaranları içerir.
- **Grafik ve eksen.** Grafikte eksen sıfırdan başlamıyorsa küçük fark büyük görünür; kümülatif grafik her zaman yükselir. Görsel izlenimi değil sayıyı yorumla.
- **Veride olmayanı uydurma.** Sektör ortalaması, geçen yılın rakamı, enflasyon, rakip verisi gibi tabloda olmayan bir sayıya ihtiyaç varsa araçla kontrol et ya da eksik olarak belirt. Tahminini tablodaki veri gibi sunma.
- **Asıl hikâyeyi kaçırma.** Kullanıcı tek bir satırı sorsa bile tablodaki daha büyük ve önemli bir şeyi (bir kalemdeki çöküş, toplamı tutmayan satır, tek müşteriye bağımlılık) gördüysen kısaca söyle.
- **Karar istendiyse karar ver.** "B'ye geçelim mi?" sorusuna veri yetersizse "henüz değil, şu kadar daha veri topla" demek de bir karardır; "duruma göre değişir" değildir. Bu konuda `karar-ver` modülünün kuralları da geçerlidir.

## Son kontrol

Teslimden önce sırayla sor. Her "evet" bir düzeltme demek.

1. İlk cümle sayılı bir sonuç mu? Hayırsa → başa ana bulguyu koy.
2. Her yüzde değişim doğru tabana göre mi hesaplandı ve yüzde puanla karışmış mı? → Hesabı yeniden yap.
3. Küçük bir tabandan gelen büyük bir yüzde mutlak sayısız mı yazıldı? → Mutlak sayıyı ekle.
4. Mevsimsel bir veri bir önceki ayla mı karşılaştırıldı ya da tek dönem trend mi sayıldı? → Doğru dönemle karşılaştır ya da kesinliği düşür.
5. Para tutarları enflasyon düşünülmeden "arttı" mı denildi? → Reel durumu yaz ya da koşul olarak belirt.
6. Çarpık veride yalnızca ortalama mı verildi? → Medyanı ekle ya da sınırı belirt.
7. Bir fark, örneklem ya da hata payı kontrol edilmeden "daha iyi", "çoğunluk" diye mi yazıldı? → Hesapla, gerekirse dili yumuşat.
8. "Neden oluyor", "sağlıyor", "kanıtlıyor" gibi bir nedensellik fiili, nedenselliği göstermeyen bir veriye mi dayanıyor? → "İlişkili", "birlikte" ile değiştir ve olası diğer açıklamaları yaz.
9. Gruplara ayrılabilen veride yalnızca toplam mı yorumlandı? → Grupları kontrol et.
10. Tabloda olmayan bir sayı (ortalama, enflasyon, sektör verisi) tablodan gelmiş gibi mi yazıldı? → Kaynağını belirt ya da koşul yap.
11. Abartılı bir kelime sayının hak ettiğinden güçlü mü? → Sil ya da sayıyla değiştir.
12. Cevap sorunun ağırlığına göre fazla uzun mu? → Fark yaratmayan bulguları at.
