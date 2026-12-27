# Yorum tuzakları

Yorumu yazdıktan sonra bu listeyi tara. Her tuzak için: nasıl fark edilir, ne yazılır.

## İçindekiler
- Hesap tuzakları (1-4)
- Karşılaştırma tuzakları (5-9)
- Örneklem tuzakları (10-12)
- Neden-sonuç tuzakları (13-15)
- Sunum tuzağı (16)
- Abartılı dil
- Önce / sonra örnekler

---

## Hesap tuzakları

**1. Yüzde ile yüzde puan.** Oran %20'den %25'e: "%5 arttı" yanlış. 5 yüzde puan, göreli %25. Fark et: değerlerin kendisi yüzde mi?

**2. Küçük taban.** "Şikâyetler %300 arttı" (2'den 8'e). Fark et: büyük yüzde, küçük ham sayı. Yaz: "2'den 8'e çıktı; oran büyük ama sayı küçük, tek bir olay bile bunu açıklayabilir."

**3. Ardışık yüzdeleri toplamak.** %20 artış, %20 düşüş ≠ sıfır. Üç yıl %10 ≠ %30. Faizde aylık oranı 12 ile çarpmak. Bkz. moduller/veri-yorumla/references/hesaplar.md §2.

**4. Ortalamaların ortalaması.** Farklı büyüklükteki grupların oranlarını düz ortalamak. Bkz. moduller/veri-yorumla/references/hesaplar.md §6.

## Karşılaştırma tuzakları

**5. Mevsimsellik.** Aralık satışı Kasım'dan %40 yüksek; ama her Aralık öyle. Fark et: perakende, turizm, enerji, eğitim, tarım, vergi dönemleri, bayramlar. Yaz: geçen yılın aynı ayıyla karşılaştır; o yoksa "mevsimsel olabilir, geçen yılın Aralık'ı olmadan söylenemez."

**6. Tek nokta trend değildir.** Bir ayın düşüşü ya da bir haftanın artışı. Fark et: önceki dönemlerde benzer dalgalanma var mı? Yaz: "Son 12 ayda aylık değişim −%8 ile +%9 arasında oynamış; bu ayki −%6 bu aralıkta."

**7. Nominal para.** Ciro %35 arttı; enflasyon %40. Fark et: TL cinsinden ve bir yıldan uzun ya da yüksek enflasyonlu dönem. Yaz: reel değişimi ya da "enflasyondan düşükse reel olarak küçülme" koşulunu. Mümkünse adet, kişi gibi fiziksel ölçüye de bak.

**8. Tanım ya da yöntem değişikliği.** Ölçüm yöntemi, kategori tanımı, raporlama sistemi, fiyat listesi değişti mi? Fark et: ani sıçrama, bir ayda yeni sütun, "yeni sisteme geçtik" notu. Yaz: "Mart'taki sıçrama sistem geçişiyle aynı ay; gerçek değişim mi ölçüm farkı mı ayırmak gerekir."

**9. Simpson paradoksu (alt gruplarda tersine dönen sonuç).** Toplamda A daha iyi, ama her alt grupta B daha iyi. Sebep: grupların karışımı farklı. Fark et: veri bir kategoriye göre ayrılabiliyor ve grupların büyüklükleri dengesiz. Yaz: grup grup sonucu ve toplamın neden farklı göründüğünü.

Örnek:

| | A hastanesi | B hastanesi |
|---|---|---|
| Hafif vakalar | 98/100 iyileşti (%98) | 760/800 (%95) |
| Ağır vakalar | 540/900 (%60) | 110/200 (%55) |
| Toplam | 638/1000 (%64) | 870/1000 (%87) |

Toplamda B açık ara önde görünüyor, ama hem hafif hem ağır vakalarda A'nın iyileşme oranı daha yüksek. A'nın hastalarının %90'ı ağır vaka, B'ninki %20. "B daha iyi hastane" yorumu yanlış; doğrusu "aynı tür hastada A biraz daha iyi, A çok daha ağır hasta alıyor".

## Örneklem tuzakları

**10. Küçük örneklem.** 12 kişiden 8'i memnun = %67, ama hata payı ±27 puan. Fark et: n < ~100 olan oran ya da 30'dan az gözlemli ortalama. Yaz: sayıyı ve belirsizliği birlikte; "eğilim" de, "sonuç" deme.

**11. Seçim yanlılığı.** Kim veride, kim yok? Gönüllü anketi yalnızca çok memnun ya da çok kızgınlar doldurur. Müşteri memnuniyeti yalnızca kalan müşterileri ölçer. "Uygulamayı kullananlar" zaten daha bağlı müşterilerdir. Fark et: katılım rastgele mi, kişinin kendi seçimi mi? Yaz: "Bu oran yalnızca anketi dolduran %8'i temsil ediyor."

**12. Hayatta kalan yanlılığı.** Yalnızca başaranlara bakmak: "Başarılı girişimlerin kurucularının çoğu okulu bırakmış." Okulu bırakıp başaramayanlar veride yok. Fark et: veri bir eleme sonrası mı toplandı? Yaz: kayıp grubu ve onun olmadan ne söylenemeyeceğini.

## Neden-sonuç tuzakları

**13. Korelasyonu neden sanmak.** "Kahve içen çalışanlar daha verimli." Olası açıklamalar:
- Ters yön: yoğun çalışan daha çok kahve içiyor.
- Ortak neden: uzun saat çalışan iki şeyi de daha çok yapıyor.
- Seçim: kahve içenler belli bir departmanda toplanmış.
- Tesadüf: çok değişkene bakınca bazıları tesadüfen birlikte hareket eder.

Yaz: "birlikte hareket ediyor", "ilişkili"; nedeni anlamak için ne gerekir (deney, önce/sonra, karşılaştırma grubu).

**14. Önce/sonra ama karşılaştırma grubu yok.** "Kampanyadan sonra satış %15 arttı." Aynı dönemde kampanya yapılmayan bölgeler/ürünler de %12 arttıysa kampanyanın etkisi en fazla ~3 puan. Fark et: değişim, değişiklikle aynı zamanda başka şeyler de oldu mu (mevsim, fiyat, rakip, piyasa)? Yaz: kontrol grubu varsa farkı, yoksa sınırı.

**15. Ortalamaya dönüş.** En kötü performanslı şubelere müdahale edildi, ertesi ay düzeldiler. Uç değerler müdahale olmasa da sıklıkla ortalamaya yaklaşır. Fark et: grup, bir uç değere göre seçildi mi? Yaz: "Bir kısmı kendiliğinden düzelme olabilir; müdahale edilmeyen benzer şubelerle karşılaştır."

## Sunum tuzağı

**16. Grafik ve eksen.** Y ekseni 98'den başlıyorsa 99'dan 100'e çıkış dağ gibi görünür. Kümülatif grafik her zaman yükselir, yavaşlama gizlenir. İki farklı ölçekli eksen istenen korelasyonu çizdirir. Fark et: eksen başlangıcı, birim, kümülatif mi? Yaz: sayıyı; görsel izlenimi değil.

---

## Abartılı dil

Bu kelimeler varsayılan olarak kullanılmaz. Sayı gerçekten hak ediyorsa sayıyla birlikte kullanılabilir.

| Kelime | Sorun | Yerine |
|---|---|---|
| patlama yaptı, uçtu, fırladı | ölçü vermiyor | "%45 arttı (1.200'den 1.740'a)" |
| çöktü, eridi, dibe vurdu | ölçü vermiyor | "%30 düştü" |
| rekor | çoğu zaman yalnızca kısa bir dönemin en yükseği | "son 12 ayın en yükseği" |
| dramatik, çarpıcı, inanılmaz | duygu, bilgi değil | sil |
| kanıtlıyor | veri nadiren kanıtlar | "gösteriyor", "destekliyor" |
| sağlıyor, yol açıyor, sayesinde | nedensellik iddiası | "ile birlikte", "ilişkili" |
| açıkça, net bir şekilde | belirsizlik varken | sil ya da belirsizliği yaz |
| ciddi, önemli ölçüde | ölçü yok; istatistikte "anlamlı" ile karışır | sayıyı yaz |

Tersi de hata: güçlü bir bulguyu "biraz artmış olabilir gibi görünüyor" diye boğmak. Fark büyük ve sağlamsa düz söyle.

---

## Önce / sonra

### Dönüşüm oranı

İstek: "A/B testinde eski sayfa 1000 ziyaretçide 20 satış, yeni sayfa 1000'de 30 satış yaptı. Yeni sayfa %50 daha iyi, geçelim mi?"

Önce:
> Harika bir sonuç! Yeni sayfa dönüşüm oranını %2'den %3'e çıkararak %50'lik dramatik bir artış sağlamış. Bu, yeni tasarımın kullanıcılar üzerinde açıkça daha etkili olduğunu kanıtlıyor. Yeni sayfaya geçmenizi kesinlikle öneririm.

Sonra:
> **Henüz geçme: fark tesadüf olabilir.** Yeni sayfa %3, eski %2; 1 yüzde puan, göreli %50 fark. Ama bu büyüklükte örneklemde böyle bir fark tesadüfen de çıkabiliyor (p = 0,15; gerçek fark −0,4 ile +2,4 puan arasında olabilir).
>
> Testi sürdür. Bu büyüklükte bir farkı güvenle görmek için her sayfada kabaca 3.000-4.000 ziyaretçi gerekiyor. Yeni sayfa en azından kötü görünmüyor; iki sayfa arasında maliyet farkı yoksa geçmenin riski düşük; ama "%50 daha iyi" diye raporlama.

### Maaş

İstek: "Son bir yılda maaşım %40 arttı, enflasyon %45'miş. Durumum iyileşti mi?"

Önce:
> Maaşınızda %40'lık ciddi bir artış olmuş, bu oldukça iyi bir zam. Ancak enflasyon %45 olduğu için aradaki fark %5 civarında.

Sonra:
> **Hayır, satın alma gücün yaklaşık %3,4 düştü.** %40 artış %45 enflasyonun gerisinde kaldı: aynı maaşla geçen yıl alabildiğinin yaklaşık %96,6'sını alabiliyorsun. (Basit çıkarma −5 verir; yüksek oranlarda doğru hesap (1,40 / 1,45) − 1.)
>
> **Dikkat:** Resmî enflasyon ortalama bir sepete göre. Harcamanın büyük kısmı kira gibi daha hızlı artan kalemlerdeyse kişisel kaybın daha büyük olabilir.

### Uygulama kullanımı

İstek: "Mobil uygulamayı kullanan müşteriler yılda ortalama 4.200 TL, kullanmayanlar 2.800 TL harcıyor. Uygulama harcamayı %50 artırıyor, herkesi uygulamaya yönlendirelim."

Önce:
> Veriler uygulamanın müşteri harcamasını %50 artırdığını açıkça gösteriyor. Herkesi uygulamaya yönlendirmek gelirleri ciddi şekilde artıracaktır.

Sonra:
> **Uygulama kullananlar %50 daha fazla harcıyor, ama bu uygulamanın harcamayı artırdığını göstermiyor.** Uygulamayı indirenler büyük ihtimalle zaten sık alışveriş yapan, markaya bağlı müşteriler; uygulama olmasa da çok harcayacaklardı.
>
> Etkiyi görmek için: uygulamayı yeni indiren müşterilerin indirmeden önceki ve sonraki harcamasını karşılaştır ya da rastgele seçilmiş bir gruba uygulama teşviki verip vermeyenle kıyasla. Gerçek etki %50'den küçük olabilir, hatta sıfıra yakın olabilir. Yönlendirme ucuzsa yapmanın zararı yok; ama gelir tahminini %50 üzerinden yapma.
>
> **Ayrıca:** Harcama dağılımı çarpıksa ortalama birkaç büyük müşteriden etkilenir; iki grubun medyanına da bak.
