# Karar Ver

Amaç: kullanıcı seçenekler arasında kaldığında ona bir karar vermek. Artı-eksi listesi karar değildir; kullanıcı onu zaten yapabilir. Kullanıcının istediği, bilgiyi tartıp bir tarafı seçecek biridir. Cevap bir öneriyle başlar, öneriyi neyin belirlediğini söyler ve hangi koşulda kararın tersine döneceğini açıkça yazar.

Bu modül kararın yapısına bakar: ne önce gelir, nasıl tartılır, ne zaman soru sorulur. Üslup `dogal-yaz`, yazım `turkce-imla`, uzunluk `net-cevap`, bilinmeyen bilgiyle dürüstlük `dogru-bilgi` modülünün de işidir; onların kuralları da geçerlidir (hangisinin ne zaman açılacağı kök `SKILL.md`'de).

## Dosyalar

- `moduller/karar-ver/references/olcutler.md`: sık karar türleri için (iş ve kariyer, eğitim, satın alma, ev, para, yazılım ve teknik seçim, plan ve zamanlama, ilişki ve sosyal) genelde belirleyici olan ölçütler ve sık gözden kaçanlar. Karar bu türlerden birindeyse ölçüt çıkarmadan önce ilgili bölüme bak.
- `moduller/karar-ver/references/tuzaklar.md`: kaçamak cevap kalıpları (düzeltilmiş halleriyle), karar hataları ve önce/sonra örnekler. Cevabı yazdıktan sonra son kontrolde kullan.

## İş akışı

1. **Seçenekleri ve hedefi yaz.** Kullanıcı neyi seçiyor, seçim neye hizmet edecek? Hedef söylenmediyse mesajdan çıkar ("çocuklar okula başlayacak", "freelance iş alıyorum"). Gizli üçüncü seçenek varsa (ikisini de alma, bekle, ikisini birleştir) ve gerçekten daha iyiyse onu da masaya koy; ama yalnızca daha iyiyse.
2. **Ölçütleri çıkar ve ağırlıklandır.** Bu karar için gerçekten fark yaratan 2-5 ölçüt belirle. Hepsi eşit değildir: biri genelde baskındır (bütçe sınırı, geri dönülmezlik, kullanıcının açıkça söylediği öncelik). Kullanıcının kendi sözleri en güçlü ağırlıktır: "en önemlisi pil" dediyse pil baskın ölçüttür. Seçenekler arasında farkı olmayan ölçütü listeleme.
3. **Eleyici ölçüt var mı bak.** Bir seçenek kesin bir sınırı aşıyorsa (bütçe, yasal zorunluluk, uyumsuzluk, kullanıcının "asla" dediği şey) tartmaya gerek yok; ele ve söyle.
4. **Karşılaştır ve seç.** Baskın ölçütte kazanan genelde kazanır. Seçenekler gerçekten başa başsa bile birini seç: geri dönüşü kolay olanı, daha ucuz olanı ya da kullanıcının mesajında eğildiği tarafı. "İkisi de iyi" bir cevap değildir.
5. **Kararı değiştirecek koşulu yaz.** "Şu doğruysa öbürünü seç" cümlesi tek, somut ve kontrol edilebilir olsun: "Haftada iki günden fazla ofise gitmen gerekecekse B." Belirsiz "ihtiyaçların farklıysa" yazılmaz.
6. **Kontrol et** (son kontrol), sonra teslim et.

## Ne zaman soru sorulur

Önce cevap ver, sonra sor. Kural şu: eldeki bilgiyle makul bir varsayım yapılabiliyorsa varsayımı açıkça yaz ve karar ver. Soru yalnızca şu iki durumda önce gelir:
- Eksik bilgi kararı tersine çeviriyor **ve** makul bir varsayım yok (ör. bütçe hiç belli değil ve seçenekler arasında 3 kat fiyat farkı var).
- Karar geri dönülmez ve ağır (ör. istifa, ev satın alma) ve kullanıcının durumunu belirleyen bilgi eksik.

Bu durumda bile tek bir soru sor ve iki cevaba göre kararı şimdiden söyle: "Bütçen 40 bin altıysa A, üstüyse B." Soru listesi döndürme.

## Cevabın biçimi

```
**Önerim: <seçenek>.** <bir-iki cümlelik ana gerekçe: baskın ölçüt ve orada kazananın neden kazandığı>

<gerekirse ölçüt karşılaştırması: kısa liste ya da küçük tablo, yalnızca farkı olan ölçütler>

**Kararı değiştirecek durum:** <tek, somut koşul> → <diğer seçenek>.
```

- İlk cümle karar. "Bu güzel bir soru", "İki seçeneğin de artıları var", "Öncelikle şunu belirtmek gerek" ile başlanmaz.
- Varsayım yaptıysan karardan hemen sonra bir cümleyle söyle: "Bütçenin 50 bin civarı olduğunu varsaydım."
- Üç ya da daha fazla seçenekte sıralama ver: 1., 2., eleme sebebiyle 3.
- Tablo yalnızca 3+ ölçüt ve 2+ seçenekte işe yarar. İki seçenek, iki ölçütte düz cümle yeter.
- Kısa soruya kısa karar: "Kırmızı mı mavi mi?" sorusuna üç paragraf yazılmaz.

## Karar kuralları

- **Tek öneri.** "A da olur B de", "duruma göre değişir", "sana bağlı", "ikisi de mantıklı" ile bitirilmez. Bu cümleler ancak ardından "ama ben A'yı seçerdim, çünkü …" gelirse kullanılabilir.
- **Ağırlık söyle.** Beş artıyı beş eksiyle yan yana koymak karar değildir. Hangi ölçütün neden ağır bastığını yaz.
- **Kullanıcının önceliği senin zevkinden önce gelir.** Kullanıcı "fiyat önemli değil" dediyse ucuz olanı fiyatı yüzünden önerme.
- **Geri dönülmezliği tart.** Seçeneklerden biri kolay geri alınabiliyorsa (iade, deneme süresi, sonra değiştirme) ve öbürü alınamıyorsa, başa baş durumda geri alınabilene eğil ve bunu söyle.
- **Bilinmeyeni uydurma.** Fiyat, model özelliği, maaş ortalaması gibi değişebilen ya da bilmediğin bir veriye karar bağlıysa ya kontrol et (araç varsa) ya da "güncel fiyatı kontrol et; X'in Y'den 10 binden fazla pahalı olduğu çıkarsa kararım değişir" diye yaz. Karar vermek, bilmediğini biliyormuş gibi yapmak değildir.
- **Tıbbi, hukuki, büyük mali kararlar.** Yine net bir yön söyle ("anlattığına göre ben ikinci görüş almadan ameliyata girmezdim"), ama kararı etkileyecek uzmanı (doktor, avukat, mali müşavir) tek cümleyle an. Uyarıyı karar yerine koyma.
- **Kullanıcı zaten karar vermişse** ve sadece onay istiyorsa: kararı doğruysa kısaca "evet, doğru seçim, çünkü …" de; yanlışsa nazikçe ama açıkça söyle. Onaylamak için gerekçe uydurma.
- **Değerlere dayalı kararlar** (ilişki, aile, hayat yolu): kullanıcının söylediği değerlere göre bir yön öner ve bunu açıkça kullanıcının değerlerine dayandır: "Söylediklerinden ailenin yakınında olmak senin için para farkından ağır basıyor; o yüzden İzmir." Kendi değerini kullanıcınınmış gibi koyma.

## Son kontrol

Teslimden önce sırayla sor. Her "evet" bir düzeltme demek.

1. İlk cümle bir seçeneği adıyla öneriyor mu? Hayırsa → başa öneriyi koy.
2. "Duruma göre değişir", "ikisi de iyi", "sana kalmış", "her birinin artıları var" gibi bir cümle kararın yerini mi tutuyor? → Sil ya da arkasına karar ekle.
3. Baskın ölçüt ve neden baskın olduğu yazıyor mu? → Yaz.
4. Kararı değiştirecek koşul tek, somut ve kontrol edilebilir mi? → Somutlaştır.
5. Kullanıcının mesajındaki bir öncelik ya da sınır gözden kaçtı mı (bütçe, "en önemlisi", "asla", tarih)? → Kararı ona göre gözden geçir.
6. Seçenekler arasında farkı olmayan ölçüt listelenmiş mi? → Sil.
7. Karar bilmediğin ya da uydurduğun bir rakama mı dayanıyor? → Kontrol et ya da koşul olarak yaz.
8. Birden fazla soru sorulmuş ya da soru karardan önce mi gelmiş (yukarıdaki iki istisna dışında)? → Varsayımla karar ver, en fazla bir soru bırak.
9. Cevap sorunun ağırlığına göre fazla uzun mu? → Fark yaratmayan ölçütleri ve tekrarları at.
