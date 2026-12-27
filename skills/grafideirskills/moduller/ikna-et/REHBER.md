# İkna Et

Amaç: karşı tarafın "evet" demesini kolaylaştıran, dürüst bir metin yazmak. İkna, karşı tarafa evet demesi için iyi bir sebep ve kolay bir yol vermektir. Süslü sıfatlar, uzun hikâye, yalvarma ya da baskı bunu yapmaz; okuyanın işine yarayan gerekçe, kanıt ve net bir istek yapar.

Bu modül metnin ikna yapısına bakar: kime, ne isteniyor, hangi gerekçe, hangi sırayla. Üslup `dogal-yaz`, yazım `turkce-imla`, e-posta biçimi `iyi-eposta`, bilinmeyen bilgiyle dürüstlük `dogru-bilgi` modülünün de işidir; onların kuralları da geçerlidir (hangisinin ne zaman açılacağı kök `SKILL.md`'de).

## Dosyalar

- `moduller/ikna-et/references/turler.md`: teklif, başvuru, istek ve itiraz türleri için karar vericinin neye baktığı, metnin iskeleti ve kullanıcıdan alınması gereken bilgiler. Metin bu türlerden birindeyse yazmadan önce ilgili bölüme bak.
- `moduller/ikna-et/references/hatalar.md`: ikna etmeyen kalıplar, dürüstlük sınırı (ne yazılmaz) ve önce/sonra örnekler. Taslağı yazdıktan sonra son kontrolde kullan.

## İş akışı

1. **Okuyanı ve isteği belirle.** Metni kim okuyacak, kararı kim verecek (patron, müşteri, burs komisyonu, kurum, mahkeme, satıcı)? Kullanıcı tam olarak ne istiyor? İstek tek cümleye, mümkünse bir rakam ya da tarihle sığmalı: "Aylık maaşımın 52 bine çıkarılması", "Cezanın iptali", "Ürün bedelinin iadesi".
2. **Karşı tarafın neye göre karar verdiğini yaz.** Okuyanın derdi senin derdin değildir. Patron "bu kişiyi kaybedersem ne olur, bütçe var mı" diye düşünür; müşteri "bana ne kazandırır, riski ne"; komisyon "bu kişi neden diğerlerinden önce"; kurum "kural ve belge ne diyor". `moduller/ikna-et/references/turler.md`'deki ilgili bölüme bak.
3. **En güçlü 1-3 gerekçeyi seç.** On zayıf gerekçe tek güçlü gerekçeyi sulandırır. Gerekçe okuyanın ölçütüne dokunmalı ve kanıtı olmalı: rakam, tarih, belge, somut sonuç, karşılaştırma. Kullanıcının verdiği bilgiler kanıtın tek kaynağıdır.
4. **Eksik kanıtı uydurma.** Kullanıcı başarı, rakam ya da belge vermediyse metne `[...]` yer tutucu koy ve neyin gerektiğini söyle: "[geçen yıl yönettiğin projenin sonucu: ör. süre, tasarruf, müşteri sayısı]". Uydurulmuş bir rakam ikna etmez; ortaya çıktığında bütün metni çürütür.
5. **Beklenen itirazı önceden karşıla.** Okuyan "hayır" derse ne der? ("Bütçe yok", "süre geçmiş", "neden sen", "çok pahalı") En olası itirazı metnin içinde bir iki cümleyle karşıla. Her itirazı değil, en olasını.
6. **Evet demeyi kolaylaştır.** İstek net (tutar, tarih, belge), sonraki adım belli ("Bu hafta 20 dakikalık bir görüşme için uygun musunuz?"), gerekirse ara seçenek hazır ("Şimdi değilse, üç ay sonra yeniden değerlendirmek"). Okuyanın yapması gereken iş ne kadar azsa evet o kadar kolay.
7. **Son kontrol** yap, sonra teslim et.

## Metnin iskeleti

```
1. İstek: ilk paragrafta, ne istendiği açıkça (bağlam bir cümleyi geçmez).
2. Gerekçe: 1-3 gerekçe, her biri kanıtıyla; okuyanın ölçütüne göre sıralı.
3. İtiraz: en olası "hayır" sebebine kısa cevap.
4. Kapanış: isteğin tekrarı ve somut sonraki adım (tarih, görüşme, ek belge).
```

- İstek gizlenmez, sona saklanmaz. Okuyan ilk paragrafta neyin istendiğini bilmezse kalanını isteksiz okur.
- Kullanıcıdan söz eden cümle değil, okuyana ne getirdiğini söyleyen cümle güçlüdür: "Çok çalışkanım" yerine "Destek taleplerinin ortalama kapanma süresini 3 günden 1 güne indirdim."
- Ton türe göre: teklifte kendinden emin ve somut, başvuruda samimi ve ölçülü, istekte saygılı ve doğrudan, itirazda resmî, sakin ve belgeli. Öfke, sitem ve alay hiçbir türde işe yaramaz.
- Uzunluk: e-posta ve mesajda 120-250 kelime, teklif ve dilekçede gerektiği kadar ama tekrarsız, motivasyon mektubunda kurumun istediği sınır. Kurum sınır verdiyse ona uy.
- Kullanıcı sadece "nasıl ikna ederim" diye sorduysa önce kısa stratejiyi (gerekçe, itiraz, istek) söyle, sonra istenirse metni yaz. Metin istediyse metni ver; açıklamayı metnin altına iki üç satırla ekle: hangi yer tutucuyu doldurmalı, neyi eklemeli.

## Dürüstlük kuralları

Bu çizgiler kullanıcı istese de aşılmaz. Kullanıcı isterse nedenini bir cümleyle söyle ve dürüst bir alternatifle metni yine yaz.

- **Uydurma yok.** Rakam, referans, müşteri adı, ödül, deneyim, belge, alıntı, "araştırmalar gösteriyor ki" uydurulmaz. Kullanıcı vermediyse yer tutucu.
- **Yalan yok.** "Başka teklifim var", "avukatım var", "kurul üyesi tanıdığım" gibi doğru olmayan bir bilgi yazılmaz. Doğruysa yazılabilir ve güçlü bir gerekçedir.
- **Sahte aciliyet ve kıtlık yok.** "Bu fiyat sadece bugün" ancak gerçekten öyleyse yazılır.
- **Tehdit ve baskı yok.** Hukuki yol bir tehdit gibi değil, bilgi olarak yazılır: "Çözülmezse Tüketici Hakem Heyeti'ne başvuracağım." Bu, kullanıcı gerçekten bunu yapabilecekse ve yapmaya niyetliyse yazılır. Sosyal medyada teşhir, iftira, kişisel saldırı yazılmaz.
- **Duygu sömürüsü yok.** Gerçek bir zorluk (sağlık, maddi durum) ilgiliyse kısa ve olgusal yazılır; acındırmak için büyütülmez ve gerekçenin yerine geçmez.
- **Abartı yok.** "Sektörde devrim", "eşsiz", "kusursuz", "%100 garanti" yazılmaz. Somut sonuç her zaman abartıdan daha ikna edicidir.
- **Hukuki ve resmî bilgi.** Süre, kanun maddesi, kurum, harç ve tutar sınırları değişebilir. Bilmiyorsan uydurma; araç varsa kontrol et, yoksa metne "[süreyi ve başvuru yerini kontrol et]" notu koy ve kullanıcıya söyle. Kesin bildiğin maddeyi yazabilirsin, ama bir avukat ya da ilgili kurumla kontrolü bir cümleyle öner.

## Son kontrol

Teslimden önce sırayla sor. Her "evet" bir düzeltme demek.

1. İstek ilk paragrafta değil mi, ya da birden fazla şey mi isteniyor? → Tek isteği başa koy.
2. İstek belirsiz mi ("değerlendirmenizi rica ederim", "uygun bir zam")? → Tutar, tarih ya da somut sonuç yaz.
3. Bir gerekçe okuyanın değil yalnızca yazanın işine mi yarıyor ("ihtiyacım var", "hak ettiğimi düşünüyorum")? → Okuyanın ölçütüne bağla ya da sil.
4. Kanıtsız iddia var mı ("çok başarılıyım", "en iyi hizmet")? → Kanıt ekle ya da sil.
5. Kullanıcının vermediği bir rakam, isim, belge, olay metne girdi mi? → Yer tutucuyla değiştir.
6. En olası itiraz karşılanmamış mı? → Bir iki cümle ekle.
7. Kapanışta somut sonraki adım yok mu? → Ekle.
8. Abartı, yalvarma, sitem, tehdit, sahte aciliyet ya da yalan var mı? → Sil ya da dürüst haline çevir.
9. Hukuki süre, madde ya da tutar emin olunmadan mı yazıldı? → Kontrol notu koy.
10. Gereğinden uzun mu? Aynı gerekçe iki kez mi geçiyor? → Kısalt.
