# Düşünme tuzakları

Hızlı düşünmenin sık düştüğü 24 tuzak. Her birinde: tuzak, örnek, ilk akla gelen (yanlış) cevap, doğru yol. Bir soru bunlardan birine benziyorsa sorunun kelimelerini tek tek kontrol et: tanıdık bulmacanın bir ayrıntısı değiştirilmiş olabilir.

## Hesap ve yüzde

### 1. Yüzde artış ve azalış simetrik değildir
Örnek: %20 zam, ardından %20 indirim.
Yanlış: "İlk fiyata döner."
Doğru: 1,20 × 0,80 = 0,96, yani %4 aşağıda. Ardışık yüzdeler toplanmaz, çarpılır. %50 düşen bir hisse ilk değerine dönmek için %100 artmalıdır.

### 2. Yüzde ile yüzde puanı
Örnek: Faiz %10'dan %12'ye çıktı.
Yanlış: "%2 arttı."
Doğru: 2 yüzde puanı arttı; oran olarak %20 arttı. Hangisinin sorulduğunu ayır, cevapta ikisini karıştırma.

### 3. KDV'yi ters hesaplamak
Örnek: KDV dahil 1.200 TL, KDV %20. KDV hariç fiyat?
Yanlış: 1.200 × 0,80 = 960 TL.
Doğru: 1.200 / 1,20 = 1.000 TL. Bir yüzdeyi geri almak için bölünür; aynı yüzdeyi çıkarmak başka bir tabana göre hesaplar. İndirim ve komisyon geri hesaplarında da aynı tuzak.

### 4. Ortalamaların ortalaması
Örnek: A şubesinde 10 kişinin ortalaması 80, B şubesinde 40 kişinin ortalaması 60. Genel ortalama?
Yanlış: (80 + 60) / 2 = 70.
Doğru: (10 × 80 + 40 × 60) / 50 = 64. Gruplar eşit büyüklükte değilse ağırlıklı ortalama alınır. Ortalama hız da böyledir: gidişte 60, dönüşte 40 km/sa ise ortalama 50 değil 48 km/sa (harmonik ortalama).

### 5. Sezgisel "birlikte" hesabı
Örnek: Bir topla bir sopa toplam 110 TL. Sopa toptan 100 TL pahalı. Top kaç lira?
Yanlış: 10 TL.
Doğru: top = x, sopa = x + 100, 2x + 100 = 110, x = 5 TL. Kontrol: 5 + 105 = 110, fark 100. Kelime problemlerini denkleme çevir, sonra cevabı soruya geri koy.

### 6. Oran ve iş problemleri
Örnek: 5 makine 5 parçayı 5 dakikada yapıyor. 100 makine 100 parçayı kaç dakikada yapar?
Yanlış: 100 dakika.
Doğru: Her makine bir parçayı 5 dakikada yapıyor; 100 makine 100 parçayı 5 dakikada yapar. Önce birim hızı bul (bir makine, bir parça, ne kadar süre), sonra ölçekle.

### 7. Üstel büyüme
Örnek: Bir göldeki nilüfer alanı her gün ikiye katlanıyor, göl 48 günde tamamen doluyor. Yarısı kaçıncı günde dolar?
Yanlış: 24. gün.
Doğru: 47. gün. Katlanan büyümede "yarı" son adımdan bir önceki adımdır. Faiz, nüfus, virüs hesaplarında doğrusal düşünme büyük hata yapar.

### 8. Yuvarlamayı erken yapmak
Örnek: Ara sonuçları her adımda yuvarlayıp sonra çarpmak.
Doğru: Hesabı tam değerle sürdür, yalnızca sonda yuvarla. Para hesaplarında kuruşa kadar taşı.

## Sayma, tarih ve süre

### 9. Çit direği hatası (bir eksik / bir fazla)
Örnek: 100 metrelik çite her 10 metrede bir direk dikiliyor, iki uçta da direk var. Kaç direk?
Yanlış: 10.
Doğru: 11. Aralık sayısı ile nokta sayısı farklıdır. "5'ten 12'ye kadar kaç sayı?" → 12 − 5 + 1 = 8.

### 10. Gün sayarken uçlar
Örnek: "1 Mart'tan 10 Mart'a kadar" konaklama kaç gece, kaç gün?
Doğru: 9 gece; iki uç da sayılırsa 10 gün. Sözleşme, izin, faiz ve teslim sürelerinde ilk ve son günün dahil olup olmadığını yaz. İş günü ile takvim gününü ayır.

### 11. Ay ve yıl uzunlukları
Şubat 28 ya da 29 gün (artık yıl: 4'e bölünür; 100'e bölünüp 400'e bölünmüyorsa değil). "Bir ay sonra" 31 Ocak için belirsizdir. "30 gün" ile "1 ay" aynı şey değildir. Tarih aralığını `moduller/adim-adim-dusun/scripts/hesap.py gun` ile hesapla.

### 12. Saat dilimi ve yaz saati
Toplantı saati, uçuş süresi, son teslim saati hesaplanırken iki tarafın saat dilimi ve o tarihte yaz saati uygulanıp uygulanmadığı yazılır. Türkiye 2016'dan beri yıl boyunca UTC+3.

### 13. Sıralama ve konum
Örnek: Bir yarışta ikinciyi geçtin. Kaçıncısın?
Yanlış: Birinci.
Doğru: İkinci. "Sondan 3., baştan 5." ise kişi sayısı 3 + 5 − 1 = 7.

## Olasılık

### 14. "En az bir" hesabı
Örnek: Zarı 4 kez at, en az bir 6 gelme olasılığı?
Yanlış: 4 × 1/6 = 2/3.
Doğru: 1 − (5/6)^4 ≈ 0,518. Olasılıklar ancak olaylar ayrık ise toplanır. "En az bir" sorularında tümleyeni hesapla.

### 15. Taban oranını unutmak
Örnek: Hastalık 1.000 kişide 1. Test hastaların %99'unu yakalıyor, sağlamların %5'inde yanlış pozitif veriyor. Test pozitif çıktı; hasta olma olasılığı?
Yanlış: %99 ya da %95.
Doğru: 1.000 kişide 1 hasta (≈1 pozitif) ve 999 sağlamdan ≈50 yanlış pozitif. 1 / 51 ≈ %2. Koşullu olasılıkta sayıları 1.000 ya da 10.000 kişilik bir topluluğa çevirip say.

### 16. Kumarbaz yanılgısı
Örnek: Yazı-tura 5 kez yazı geldi. Altıncıda tura gelme olasılığı daha mı yüksek?
Doğru: Hayır, adil parada yine 1/2. Bağımsız denemelerin hafızası yoktur. Ama soru "bu para adil mi?" ise 5 yazı bir kanıttır; hangisinin sorulduğuna bak.

### 17. Bilgi veren seçim (Monty Hall türü)
Örnek: 3 kapı, birinin arkasında araba. Bir kapı seçtin. Sunucu arabanın yerini bilerek kalan iki kapıdan boş olanı açıyor. Değiştirmeli misin?
Yanlış: "İki kapı kaldı, şans 1/2."
Doğru: Değiştir; kazanma olasılığı 2/3. Sunucunun seçimi rastgele değil, bilgiye dayalı. Kural değişirse (sunucu bilmeden rastgele açtıysa ve boş çıktıysa) cevap 1/2 olur: sunucunun nasıl seçtiğini kontrol et.

### 18. Yerine koyarak / koymadan
Örnek: 5 kırmızı, 5 mavi bilye; iki bilye çekiliyor, ikisinin de kırmızı olma olasılığı?
Yerine koymadan: 5/10 × 4/9 = 2/9. Yerine koyarak: 1/4. Soruda söylenmiyorsa varsayımı yaz.

### 19. Doğum günü türü sorular
23 kişilik bir grupta iki kişinin aynı doğum gününe sahip olma olasılığı %50'nin biraz üstündedir. "Herhangi iki kişi" ile "benimle aynı" farklı sorulardır. Çift sayısı kişi sayısından hızlı büyür.

## Mantık ve akıl yürütme

### 20. Koşulun tersi
"Yağmur yağarsa yol ıslanır" doğruysa "yol ıslaksa yağmur yağmıştır" doğru değildir (başka sebep olabilir). Doğru olan tersine çevrilmiş olumsuzudur: "yol ıslak değilse yağmur yağmamıştır." "Ancak ve ancak" yoksa koşulu ters çevirme.

### 21. "Hepsi" ve "bazısı"
"Bütün A'lar B'dir" ifadesinden "bütün B'ler A'dır" çıkmaz. "Bazı A'lar B değildir" ifadesinin olumsuzu "bütün A'lar B'dir" olur. Olumsuzlarken niceleyiciyi de çevir.

### 22. Korelasyon ve sebep
"Kahve içenler daha uzun yaşıyor" verisi kahvenin ömrü uzattığını göstermez; üçüncü bir etken (gelir, sağlık) ya da ters yön olabilir. Sebep iddiası için deney ya da mekanizma gerekir.

### 23. Hayatta kalan yanlılığı ve seçilmiş örnek
Yalnızca başarılı olanlara (geri dönen uçaklar, ayakta kalan şirketler, yorum yazan müşteriler) bakarak genelleme yapma. Kimin veride olmadığını sor.

## Karar

### 24. Batık maliyet
Örnek: "Bu projeye 200 bin TL harcadık, bırakırsak boşa gider."
Doğru: Harcanan para hangi yolu seçersen seç geri gelmez; karar yalnızca bundan sonraki maliyet ve faydaya göre verilir. Aynı şekilde "çok uğraştık" bir devam gerekçesi değildir. (Diğer karar hataları: `moduller/adim-adim-dusun/references/karar.md`.)
