# Hesaplar

Her hesap `moduller/veri-yorumla/scripts/hesap.py` ile de yapılabilir; komut adı başlıkta. Kod çalıştırabiliyorsan kafadan hesaplama.

## İçindekiler
1. Yüzde değişim ve yüzde puan (`degisim`)
2. Ardışık yüzdeler
3. Reel değişim, enflasyon (`reel`)
4. Yıllık bileşik büyüme (`cagr`)
5. Ortalama, medyan, dağılım (`ozet`)
6. Ağırlıklı ortalama (`agirlikli`)
7. Pay ve katkı
8. Bir oranın hata payı (`oran-hata`)
9. İki oranı karşılaştırmak, A/B testi (`ab`)
10. Kaç gözlem gerekir

---

## 1. Yüzde değişim ve yüzde puan

- Yüzde değişim = (yeni − eski) / eski × 100
- Yüzde puan farkı = yeni oran − eski oran (yalnızca değerlerin kendisi yüzde olduğunda)

Örnek: dönüşüm oranı %2'den %3'e çıktı.
- Doğru: "1 yüzde puan arttı" ya da "göreli olarak %50 arttı". En açığı ikisini birlikte yazmak.
- Yanlış: "%1 arttı" (bu %2,02 demek olurdu).

Taban sıfır ya da çok küçükse yüzde değişim ya tanımsızdır ya da yanıltır. 2 şikâyetten 8'e: %300 artış, ama 6 şikâyet. Mutlak sayıyı mutlaka yaz.

Düşüş ve geri dönüş simetrik değildir: %50 düşen bir değerin eski haline dönmesi için %100 artması gerekir.

## 2. Ardışık yüzdeler

Yüzdeler toplanmaz, çarpılır.
- %20 artış sonra %20 düşüş: 100 → 120 → 96. Net −%4, sıfır değil.
- Üç ay üst üste %10 artış: 1,1³ = 1,331, yani %33,1 (%30 değil).
- Aylık %4,25 faiz yıllık %51 değil, (1,0425¹² − 1) = %64,8 eder (bileşik).

## 3. Reel değişim, enflasyon

Reel değişim = (1 + nominal) / (1 + enflasyon) − 1

Örnek: maaş %40 arttı, aynı dönemde enflasyon %45.
- (1,40 / 1,45) − 1 = −%3,4. Satın alma gücü düştü.
- Basit çıkarma (40 − 45 = −5) düşük oranlarda yaklaşık doğrudur, yüksek oranlarda yanıltır.

Kurallar:
- Dönemler aynı olmalı: yıllık artışı yıllık enflasyonla, aynı aylar arasında karşılaştır.
- Enflasyon rakamı tabloda yoksa uydurma. Kullanıcıdan iste, araçla kontrol et ya da koşul olarak yaz: "Bu dönemde enflasyon %40'ın üstündeyse reel olarak düşüş."
- Döviz cinsinden karşılaştırma ayrı bir sorudur; kur değişimini de enflasyon gibi hesaba kat.

## 4. Yıllık bileşik büyüme (CAGR)

CAGR = (bitiş / başlangıç)^(1 / yıl) − 1

Örnek: 5 yılda 100'den 200'e. Toplam %100, ama yıllık %20 değil, %14,9.

"Yıl" sayısı dönem sayısıdır: 2020 sonundan 2025 sonuna 5 yıl. 2020 başından 2025 sonuna 6.

## 5. Ortalama, medyan, dağılım

- Ortalama uç değerlerden çok etkilenir. Medyan (ortadaki değer) etkilenmez.
- Ortalama medyandan belirgin şekilde büyükse dağılım sağa çarpıktır: maaş, gelir, servet, ev fiyatı, sipariş tutarı, bekleme süresi, sosyal medya etkileşimi.

Örnek: 6 çalışanın maaşı 35, 38, 40, 42, 45 ve 250 bin.
- Ortalama 75 bin; altı kişiden beşi bunun yarısından az alıyor.
- Medyan 41 bin. "Tipik çalışan" için doğru sayı bu.

Yaygınlık için standart sapma, çeyrekler arası aralık ya da en küçük/en büyük verilebilir. Kullanıcıya teknik terim gerekmiyorsa "çoğu 38-45 bin arasında, biri 250 bin" demek yeter.

## 6. Ağırlıklı ortalama

Gruplar farklı büyüklükteyse grupların oranlarının düz ortalaması alınmaz.

Örnek: A şubesinde 900 müşterinin %10'u, B'de 100 müşterinin %30'u şikâyet etti.
- Yanlış: (10 + 30) / 2 = %20.
- Doğru: (90 + 30) / 1000 = %12.

"Ortalamaların ortalaması" ancak grupların büyüklüğü eşitse doğrudur.

## 7. Pay ve katkı

- Pay = parça / toplam × 100. Payların toplamı %100 etmeli; etmiyorsa yuvarlama, eksik kategori ya da çoklu seçim var. Söyle.
- Büyümeye katkı: toplam 1000'den 1100'e çıktı, bunun 80'i A ürününden geldi → artışın %80'i A'dan. "A %80 büyüdü" ile karıştırma.
- Tek müşteri, tek ürün ya da tek kanal toplamın büyük kısmını oluşturuyorsa (ör. %40+) bağımlılık riski olarak belirt.

## 8. Bir oranın hata payı

Rastgele örneklemde %95 hata payı ≈ 1,96 × √(p(1−p)/n)

| n | p = %50 için hata payı |
|---|---|
| 100 | ±9,8 puan |
| 400 | ±4,9 puan |
| 1000 | ±3,1 puan |
| 2500 | ±2,0 puan |

Örnek: 120 kişilik ankette %52 "evet". Hata payı ±8,9 puan; gerçek oran %43 ile %61 arasında olabilir. "Çoğunluk evet diyor" denemez; "kabaca yarı yarıya" denir.

Uyarılar:
- Bu formül rastgele seçilmiş örneklem içindir. Gönüllü anket, sosyal medya oylaması, müşterilerin bir kısmı gibi seçilmiş örneklemde hata payı hesaplanamaz; asıl sorun yanlılıktır ve n büyüdükçe kaybolmaz.
- Alt gruplarda (yalnızca kadınlar, yalnızca İzmir) n küçülür, hata payı büyür.
- Oran %0'a ya da %100'e yakın ya da n küçükse Wilson aralığını kullan (`moduller/veri-yorumla/scripts/hesap.py oran-hata` verir).

## 9. İki oranı karşılaştırmak, A/B testi

Soru: B'nin oranı A'dan yüksek; bu fark gerçek mi, tesadüf mü?

İki oran z testi (`moduller/veri-yorumla/scripts/hesap.py ab X1 N1 X2 N2`) fark, p değeri ve farkın %95 güven aralığını verir.

Örnek 1: A 1000 ziyaretçide 20 dönüşüm (%2), B 1000'de 30 (%3).
- Göreli fark %50, ama p = 0,15 ve farkın güven aralığı −0,4 ile +2,4 puan (sıfırı içeriyor).
- Yorum: "B önde ama fark tesadüf olabilir. Karar için her kolda birkaç bin ziyaretçi daha gerekir."

Örnek 2: Aynı oranlar 10.000'er ziyaretçide (200 ve 300 dönüşüm).
- p < 0,001, aralık +0,6 ile +1,4 puan. Fark gerçek.

Kurallar:
- p < 0,05 "fark büyük" demek değildir, "tesadüfle açıklamak zor" demektir. Farkın büyüklüğünü ayrıca yorumla.
- p ≥ 0,05 "fark yok" demek değildir, "bu veriyle fark gösterilemedi" demektir.
- Test bitmeden sonuçlara tekrar tekrar bakıp ilk anlamlı görünen anda durmak, sahte pozitifleri artırır. Test süresi ve örneklem önceden belirlenmeli.
- Çok sayıda metrik ya da alt grup karşılaştırılırsa birkaçı tesadüfen "anlamlı" çıkar (20 karşılaştırmada ~1). Önceden belirlenmiş ana metriğe bak.
- Haftanın günü etkisi olan işlerde test en az bir tam hafta (tercihen iki) sürmeli.

## 10. Kaç gözlem gerekir

Kabaca: taban oranı p olan bir metrikte göreli %d'lik bir farkı (%80 güç, %5 anlamlılık) yakalamak için her kolda gereken gözlem ≈ 16 × p(1−p) / (p × d)².

Örnek: taban %2, %20'lik göreli artış (yani %2,4) aranıyor.
- 16 × 0,02 × 0,98 / (0,004)² ≈ 19.600 ziyaretçi, her kolda.

Bu sayı genelde beklenenden büyüktür; küçük testlerin "sonuçsuz" çıkması normaldir. Kullanıcıya "kaç kişi daha" sorusunun cevabı olarak bu kaba hesabı ver ve kaba olduğunu söyle.
