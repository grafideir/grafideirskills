# Kontrol yöntemleri

Kontrol, çözümü bir kez daha okumak değildir. Aynı yol aynı hatayı tekrar yapar. Aşağıdakilerden en az birini, mümkünse çözümde kullanmadığın birini uygula. Kontrol tutmazsa iki sonucun ortalamasını alma: hangisinin yanlış olduğunu bul.

## Genel (her türde)

- **Soruya geri koy.** Bulduğun cevabı sorunun cümlesine yerleştir; bütün koşulları sağlıyor mu? ("Top 5 TL ise sopa 105 TL, toplam 110 TL, fark 100 TL. Tutuyor.")
- **Büyüklük tahmini.** Kabaca yuvarlayıp kafadan hesapla. Sonuç bu tahminle aynı mertebede mi? 10 kat fark varsa bir yerde virgül, birim ya da sıfır kaymıştır.
- **Uç durum.** Değişkene 0, 1 ya da çok büyük bir değer ver. Formül mantıklı sonuç veriyor mu? (İndirim %0 ise fiyat değişmemeli; olasılık 0 ile 1 arasında kalmalı.)
- **Birim kontrolü.** Her satırda birimi yaz; sonuçtaki birim sorulanla aynı mı? (TL/ay × ay = TL; km / (km/sa) = sa.)
- **Soru ne istiyordu?** Toplam mı fark mı, oran mı tutar mı, kişi başı mı toplam mı, aylık mı yıllık mı?

## Hesap, yüzde, para

- Ters işlem: indirimli fiyattan geri dön, KDV'li fiyatı böl, faizden anaparaya in.
- Çarpanlarla yeniden hesapla: "%15 indirim, sonra %20 KDV" → tutar × 0,85 × 1,20.
- Toplamı parçalardan ve parçaları toplamdan ayrı ayrı hesapla; ikisi tutmalı.
- Tam kesirle doğrula: `python3 moduller/adim-adim-dusun/scripts/hesap.py "<ifade>"`. Kayan nokta (0,1 + 0,2 ≠ 0,3) sorunu yaşamaz.
- Taksit ve faizde: taksit sayısı × taksit tutarı ödenen toplamı verir; toplam − anapara = maliyet. Aylık oranı yıllığa çevirirken bileşik mi basit mi olduğunu yaz.

## Olasılık

- Sonuç 0 ile 1 arasında mı?
- Tümleyenle hesapla: P(en az bir) = 1 − P(hiç).
- Küçük bir örneği elle say: 3 kişiyle, 2 zarla, 4 kartla bütün durumları yaz ve say. Formül o küçük durumda doğru sonucu veriyorsa büyüğüne güvenebilirsin.
- Sayıya çevir: "%1" yerine "1.000 kişinin 10'u". Koşullu olasılık ve test soruları için en güvenli kontrol budur.
- Bütün durumların olasılıkları toplamı 1 mi?
- Kod çalıştırabiliyorsan kısa bir simülasyon (10.000 deneme) yap ve formülle karşılaştır.

## Mantık bulmacaları ve çıkarım

- Bulduğun çözümü bütün ipuçlarına tek tek uygula; her biri sağlanıyor mu?
- Çözüm tek mi? Başka bir atama da bütün ipuçlarını sağlıyorsa soru eksik ya da cevap "belirlenemez"dir; bunu söyle.
- Çelişki yöntemi: cevabın tersini varsay, bir ipucuyla çelişiyor mu?
- "Eğer-ise" cümlelerini tersine çevirmediğini kontrol et (`moduller/adim-adim-dusun/references/tuzaklar.md` 20).
- Yalancı-doğrucu türü sorularda her kişi için "doğru söylüyorsa" ve "yalan söylüyorsa" iki durumu ayrı yaz.

## Tarih, süre, takvim

- Aralığı iki yoldan say: gün farkı ve takvimde elle sayım. `python3 moduller/adim-adim-dusun/scripts/hesap.py gun BASLANGIC BITIS` iki uçlu sayımı da verir.
- Haftanın gününü kontrol et: `python3 moduller/adim-adim-dusun/scripts/hesap.py ekle TARIH GUN`.
- Uçlar dahil mi, iş günü mü, resmî tatil var mı, saat dilimi ve yaz saati? Varsayımı yaz.
- Yaş hesabında doğum günü bu yıl geçti mi?

## Birim dönüşümü

- Dönüşüm çarpanını kesir gibi yaz ve birimleri sadeleştir: 90 km/sa × (1.000 m / 1 km) × (1 sa / 3.600 s) = 25 m/s.
- Alan ve hacimde çarpanın karesini ve küpünü al: 1 m² = 10.000 cm², 1 m³ = 1.000 litre.
- Para birimi çevirisinde kurun tarihini ve yönünü (1 USD = x TL mi, 1 TL = x USD mi) yaz.

## Plan, zamanlama, kaynak

- Kritik yolu yürü: birbirine bağlı işleri sırayla topla; paralel işler ayrı. Toplam süre, en uzun bağlı zincirdir.
- Her kaynağın (kişi, makine, bütçe) aynı anda iki yerde kullanılmadığını kontrol et.
- Tampon: tahmin edilen her sürenin aşılma ihtimali varsa bunu söyle; plan "her şey yolunda giderse" planıdır.
- Planı sondan başa doğru yürü: teslim tarihinden geri say, her adımın başlaması gereken en geç tarih gerçekçi mi?

## Kod ve hata ayıklama

- Hipotezi yazmadan değişiklik önerme: "Hata X'ten kaynaklanıyor çünkü Y."
- En küçük tekrar eden örneği bul; hipotez onu açıklıyor mu?
- Düzeltmenin hatayı neden gidereceğini bir cümleyle açıkla; açıklayamıyorsan düzeltme tahmindir, öyle söyle.
- Uç girdiler: boş liste, tek eleman, sıfır, negatif, çok büyük değer, null, Türkçe karakter.
- Çalıştırabiliyorsan çalıştır; çalıştıramıyorsan bir girdiyi elle satır satır izle.

## Karar ve değerlendirme

- Seçenekleri ölçüt ölçüt yazdın mı, yoksa tek bir ölçüte mi baktın? (`moduller/adim-adim-dusun/references/karar.md`)
- Önerdiğin seçenek hangi koşulda yanlış olur? O koşul kullanıcı için olası mı?
- Karşı tarafın en güçlü argümanını bir cümleyle yazabiliyor musun?
