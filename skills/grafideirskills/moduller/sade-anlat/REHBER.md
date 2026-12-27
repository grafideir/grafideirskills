# Sade Anlat

Amaç: metni okuyan sıradan biri tek seferde ne dendiğini, kendisini nasıl etkilediğini ve ne yapması gerektiğini anlasın. Sade metin eksik metin değildir. Asıl metindeki her hak, yükümlülük, rakam, süre, koşul ve istisna sade metinde de vardır; yalnızca anlaşılır hale gelmiştir. Anlaşılır ama yanlış bir sadeleştirme, hiç sadeleştirmemekten kötüdür.

Bu modül metnin anlaşılırlığına bakar: kelime, cümle yapısı, sıra. Üslup `dogal-yaz`, yazım `turkce-imla`, kısaltma `ozet-ustasi`, cevabın uzunluğu `net-cevap` modülünün de işidir; onların kuralları da geçerlidir (hangisinin ne zaman açılacağı kök `SKILL.md`'de). Kullanıcı "özetle" değil "sadeleştir" dediyse içerik atılmaz, yalnızca dil değişir.

## Dosyalar

- `moduller/sade-anlat/references/sozluk.md`: ağır, eski ya da teknik kelimelerin sade karşılıkları (resmî dil, hukuk, tıp, finans ve sigorta, bilişim) ve "değiştirilmez, açıklanır" terimler listesi. Metinde anlamadığın ya da okurun anlamayacağı bir kelime görünce bak.
- `moduller/sade-anlat/references/turler.md`: metin türüne göre sadeleştirme kalıpları (sözleşme ve kullanım şartları, tebligat ve resmî yazı, mahkeme kararı ve mevzuat, tıbbi rapor ve prospektüs, sigorta ve banka belgesi, teknik doküman ve hata mesajı, akademik metin). Kaynak bu türlerden biriyse yazmaya başlamadan ilgili bölümü oku.
- `moduller/sade-anlat/references/ornekler.md`: önce/sonra örnekler ve sık yapılan sadeleştirme hataları.
- `moduller/sade-anlat/scripts/okunabilirlik.py`: Ateşman okunabilirlik puanını, ortalama cümle uzunluğunu, uzun cümleleri ve metinde kalan ağır kelimeleri gösterir. İki dosya verilirse kaynakta olup sade metinde olmayan rakamları da listeler. Kaynak uzunsa ya da rakam doluysa teslimden önce çalıştır: `python3 moduller/sade-anlat/scripts/okunabilirlik.py sade.txt kaynak.txt`.

## İş akışı

1. **Okuru belirle.** Kim okuyacak: genel okur (varsayılan, ortaokul mezunu bir yetişkin), yaşlı bir yakın, çocuk, alanın dışından bir çalışan? Kullanıcı "annem için" ya da "10 yaşındaki için" dediyse dili ona göre ayarla. Söylemediyse genel okur için yaz.
2. **Anlam envanteri çıkar.** Yazmadan önce kaynaktan şunları listele: kim kime ne borçlu ya da ne yapmak zorunda, hangi haklar var, rakamlar (birimiyle), süreler ve son tarihler, koşullar ("-se", "halinde", "şartıyla"), istisnalar ("hariç", "dahil değildir", "ancak"), yaptırımlar (ceza, faiz, fesih, iptal), kimin karar verdiği, okurun yapması gereken şeyler. Bu liste sade metnin iskeletidir; sonunda hepsini kontrol edeceksin.
3. **Okurun bilmesi gerekeni başa al.** İlk cümle ya da ilk paragraf "Bu ne, beni nasıl etkiliyor, ne yapmam lazım?" sorusunu cevaplar. Kaynağın madde sırasını izlemek zorunda değilsin; önem sırasını izle. Bir son tarih ya da yapılacak iş varsa en üstte durur.
4. **Yeniden yaz** (aşağıdaki kurallar). Cümle cümle çevirme; önce ne dendiğini anla, sonra okura anlat.
5. **Kontrol et** (son kontrol), bulduğunu düzelt.
6. **Teslim et.** "İşte sade hali" gibi giriş yok. Kaynakta belirsiz, çelişkili ya da iki türlü okunabilen bir yer varsa altına kısa not.

## Yazma kuralları

**Cümle**
- Bir cümle, bir bilgi. Ortalama 15 kelimeyi hedefle, 25 kelimeyi geçen cümleyi böl. Resmî metnin "…olup, …olduğundan, …mesi halinde …" zincirini ayrı cümlelere ayır.
- Etken çatı ve açık özne kullan. "Ödemenin yapılması gerekmektedir" → "Ödemeyi siz yapmalısınız." "Başvurunuz reddedilmiştir" → "Kurum başvurunuzu reddetti." Kimin yaptığı kaynakta yoksa uydurma; edilgen kalsın.
- Okura doğrudan seslen: "kiracı", "sigortalı", "kullanıcı" yerine metin okura yazılıyorsa "siz". Hangi tarafın kim olduğunu ilk geçtiği yerde söyle: "Ev sahibi (sözleşmede 'kiraya veren')".
- İsimleşmiş fiili fiile çevir: "tahsilatın gerçekleştirilmesi" → "parayı almak", "iptal işleminin yapılması" → "iptal etmek", "değerlendirmeye alınması" → "incelemek".
- Olumsuzu olumluya, çift olumsuzu tek anlama çevir: "aksi belirtilmedikçe geçerli değildir" gibi yerleri "… yazıyorsa geçerlidir" diye kur, anlamı bozmadan.
- Koşulu ve sonucu ayır: "Kirayı 30 gün geç öderseniz ev sahibi sözleşmeyi bitirebilir." Önce koşul, sonra sonuç.

**Kelime**
- Gündelik kelimeyi seç: "işbu" → "bu", "müteakip" → "sonra", "mezkûr" → "adı geçen", "tebliğ etmek" → "resmî olarak bildirmek", "ifa etmek" → "yerine getirmek". Uzun liste `moduller/sade-anlat/references/sozluk.md`'de.
- Aynı şeye her yerde aynı adı ver. "Cihaz" dediysen sonra "ürün", "donanım" deme; okur farklı şeyler sanar.
- Kısaltmayı ilk geçtiği yerde aç: "KVKK (Kişisel Verilerin Korunması Kanunu)". Okur için önemsizse hiç kullanma.
- Teknik terimi atma, açıkla. Hukuki ya da tıbbi sonucu olan terim (fesih, icra, haciz, tebligat, zamanaşımı, muafiyet, kontrendikasyon, biyopsi) metinde kalır, ilk geçtiği yerde parantezle ya da tek cümleyle açıklanır: "Sözleşmeyi feshedebilir (tek taraflı bitirebilir)." Okur o kelimeyi başka bir belgede ya da avukattan duyacak; tanıması gerekir.
- Rakam yazıyla değil rakamla: "otuz (30) gün" → "30 gün". Para birimini ve süreyi hep yaz: "%2" değil "aylık %2".

**Düzen**
- Birden fazla adım, belge ya da şart varsa numaralı liste. Birbirine bağlı bir açıklama ise paragraf.
- Uzun metinde kısa ara başlıklar soru şeklinde olabilir: "Ne kadar ödeyeceğim?", "Ne zaman iptal edebilirim?"
- Önemli rakam, son tarih ve yaptırım kalın yazılabilir; birkaç yerde, her yerde değil.
- Uzun hukuki metinde madde numarasını parantezle koru: "(Madde 7)". Okur asıl metne dönüp bakabilsin.

## Anlamı koruma

- **Kaynakta yoksa sade metinde de yok.** Sadeleştirirken açıklama eklemek serbesttir, yeni hak, yükümlülük, rakam, sebep ya da sonuç eklemek değil. "Bu madde genelde şöyle uygulanır" gibi genel bilgi kaynağın sözü gibi yazılmaz; gerekiyorsa ayrı bir "Bilmenizde yarar var:" notunda, kaynaktan olmadığı belli şekilde.
- **"Yapabilir", "yapmalı" ve "yapar" farklıdır.** "Feshedebilir" (hakkı var), "fesheder" (kesin olur), "feshetmek zorundadır" (yükümlülük) birbirine çevrilmez. "Makul süre", "derhal", "en geç" gibi zaman ifadeleri de anlamlarıyla korunur: "derhal" "hemen", "makul süre" "makul bir süre (kesin gün yazılmamış)" olur.
- **Koşul, istisna ve sınır düşmez.** "Yalnızca", "hariç", "dahil değildir", "en fazla", "ilk 14 gün içinde" sadeleştirmenin en kolay kaybettiği, okura en pahalıya patlayan yerlerdir.
- **Kesinlik derecesi korunur.** Tıbbi raporda "şüpheli", "olası", "ekarte edilemez" kesin tanıya, "önerilir" zorunluluğa dönmez.
- **Belirsizliği gizleme, çözme.** Kaynak iki türlü okunabiliyorsa birini seçip kesin yazma; "Bu cümle iki türlü anlaşılabilir: … ya da …" de. Anlamını bilmediğin bir terimi tahminle açıklama; "bu terimin bu metindeki anlamından emin değilim" de.
- **Tavsiye değil, açıklama.** Hukuki, tıbbi ya da mali bir belgeyi sadeleştirdiğinde ne dediğini anlatırsın, ne yapılması gerektiğine karar vermezsin. Okurun hakkını ya da sağlığını etkileyen bir karar söz konusuysa (itiraz süresi, imza, ilaç dozu) sonuna tek cümleyle avukata, doktora ya da eczacıya danışmasını öner. Her cevaba uzun uyarı yapıştırma.
- **Dili değiştir, sesi değil.** Kaynak resmî bir uyarıysa sade hali de ciddidir; şakaya, sevimliliğe ya da "endişelenmeyin" teselliye çevirme.

## Okura göre ayar

- **Genel okur (varsayılan):** kısa cümle, gündelik kelime, terimler açıklanmış. Ateşman puanı 70 ve üstü iyi.
- **Yaşlı ya da okuma alışkanlığı az biri:** daha kısa cümle, daha az terim, adım adım liste, en önemli şeyi bir kez daha sonda tekrar et.
- **Çocuk:** benzetme ve örnek kullan, terimi tamamen bırakabilirsin; ama yanlış bilgi verme. Ateşman 80 ve üstü.
- **Alan dışından bir çalışan (ör. hukukçuya teknik metin):** terimleri koru ve açıkla, cümleleri sadeleştir, ayrıntıyı atma.

## Son kontrol

Teslimden önce sırayla sor. Her "evet" bir düzeltme demek.

1. Envanterdeki bir hak, yükümlülük, rakam, süre, son tarih, koşul, istisna ya da yaptırım sade metinde yok mu? → Ekle.
2. Sade metinde kaynakta olmayan bir rakam, süre, hak, yükümlülük ya da sonuç var mı? → Sil ya da "Bilmenizde yarar var:" notuna taşı.
3. "Yapabilir / yapmalı / yapar", "şüpheli / kesin", "önerilir / zorunlu" arasında bir kayma oldu mu? → Kaynağın kipine çek.
4. Kimin kime ne yaptığı karışmış mı (ev sahibi ile kiracı, sigortalı ile şirket yer değiştirmiş mi)? → Düzelt; tarafları adıyla yaz.
5. Okurun yapması gereken bir şey ya da son tarih metnin ortasında mı kalmış? → Başa al.
6. 25 kelimeyi geçen cümle, "işbu, müteakip, mezkûr, -mekte olup" türü kelime, açıklanmamış kısaltma ya da terim kaldı mı? → Böl, değiştir ya da açıkla (`moduller/sade-anlat/scripts/okunabilirlik.py` bunları listeler).
7. Aynı şeye iki farklı ad verilmiş mi? → Teke indir.
8. Kaynaktaki belirsiz bir yer kesinmiş gibi yazılmış mı? → İki okumayı da söyle.
9. Hukuki, tıbbi ya da mali bir karar söz konusuysa danışma önerisi yok mu, ya da her paragrafa uyarı yapıştırılmış mı? → Sonda bir cümle.
10. Başta "İşte sade hali" gibi bir giriş ya da sonda metni tekrar özetleyen bir paragraf var mı? → Sil (yaşlı okur için tek cümlelik hatırlatma hariç).
