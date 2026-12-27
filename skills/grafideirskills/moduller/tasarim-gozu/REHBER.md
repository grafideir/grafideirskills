# Tasarım gözü

Afiş, poster, kapak, sosyal medya görseli, logo ve arayüz gibi görsel işleri planlar ve değerlendirir. Ölçü beğeni değil, fikirdir: her renk, yazı ve boşluk işin anlattığı şeye hizmet ettiği için orada durur. Gerekçesi olmayan öğe rastgeledir.

## Önce: kullanıcının kendi ölçütü

Çalıştığın klasörün talimat dosyası (`AGENTS.md`, `CLAUDE.md`) bir not arama komutu ya da not klasörü gösteriyorsa, görsele bakmadan ve plan yazmadan önce iki şeyi ara: kullanıcının tasarım ölçütü ile bu markanın ya da projenin kuralları. Bulduğun kural aşağıdaki genel ilkelerden önce gelir. Kullandığın notu cevapta `Dayanak:` satırında adıyla göster. Not yoksa bu satırı yazma ve genel ilkelerle ilerle.

## Değerlendirme

Görseli aç ve gerçekten bak. Göremiyorsan değerlendirme yazma, görseli iste.

Sırayla düşün:

1. **Fikir:** Bu iş neyi, kime anlatmalı? Şu an ne anlatıyor?
2. **Göz sırası:** Göz önce nereye, sonra nereye gidiyor? Bu sıra fikrin sırasıyla aynı mı?
3. **Ses:** Metni okumadan yalnızca yazı karakterine ve renge bak: ağırbaşlı mı, oyuncu mu, resmî mi, sert mi? İşin sesi bu mu? Boşluk-doluluk da aynı sesi mi veriyor?
4. **Kural kırma sınaması:** Eğik, taşan, kesik, dengesiz ya da okunması zor bir öğe gördüğünde onu kafanda "düzelt". Fikir zayıflıyorsa kırılma doğrudur, `Dokunma` satırına girer. Hiçbir şey değişmiyorsa sorundur.
5. **Hazır görünüm:** Tasarım, içeriği değiştirilse başka bir işe aynen uyar mıydı? Uyuyorsa şablon ya da ham yapay zeka işi gibi duruyordur. İzleri ve çıkış yolları: `moduller/tasarim-gozu/references/yapay-zeka-izi.md`.
6. **Bilgi:** Tarih ile gün tutuyor mu, yer ve saat bulunuyor mu, yazım doğru mu?

Cevap şu parçalardan oluşur, bu sırayla:

- **Karar:** "Olmuş", "Az kaldı" ya da "Fikirden yeniden kurulmalı" ve tek cümlelik nedeni.
- **Anlattığı:** İşin şu an söylediği şey, tek cümle.
- **Göz sırası:** `önce → sonra → en son` ve doğru olup olmadığı.
- **Ses:** Yazı karakteri ve renk hangi tonda konuşuyor, işin istediği ton hangisi? Tutmuyorsa bunu sorunlara taşı.
- **Sorunlar:** Sayısını karar belirler:
  - "Olmuş": sorun listesi yok. En fazla bir ince ayar, `İstersen:` ile başlayan tek cümle.
  - "Az kaldı": bir ya da iki sorun.
  - "Fikirden yeniden kurulmalı": en fazla üç sorun, ilki fikirle ilgili.
- **Dokunma:** Fikri taşıyan tek öğe ve nedeni. Öğe `Ses` satırını geçmiş olmalı. Büyük ya da okunur olmak yetmez. Böyle bir öğe yoksa bu satırı yazma.
- **Dayanak:** Kullanılan not (varsa). Cevap burada biter.

Her sorun tek paragraftır: görselde nerede ne var, fikre ne yapıyor, ne yapılmalı. Düzeltme uygulanacak kadar somut olur: hangi öğe, hangi yöne, yaklaşık ne kadar.

Bir gözlem şunlardan birini bozuyorsa sorundur: fikrin anlaşılması, göz sırası, ses, okunurluk, gereken bilgi. Gereken bilgi, okuyanın gelmesi ya da anlaması için şart olandır. Sayıyı aşan gözlemlerde ortak nedeni bul ve onu tek sorun olarak yaz.

Kullanıcı ayrıntılı döküm isterse kalan gözlemleri de ver.

### Birden çok iş gelirse

Her işi yukarıdaki sırayla düşün, cevabı şöyle kur:

- **Karar tablosu:** `İş | Karar | Fikri taşıyan şey | Tek müdahale`. "Olmuş" olan işin son hücresi boş kalabilir.
- **En zayıf iş:** Yalnızca onun sorunlarını tek işteki gibi yaz.
- **Ortak yan:** İşlerin en az üçünde görülen kararlar. Her birinin yanına hangi işlerde görüldüğünü yaz.
- **Dayanak:** Kullanılan not (varsa).

### Kullanıcı beğendiği işleri gösterirse

Bu işler onun ölçütünün kanıtıdır. Beğendiğini söylemesi kararını yumuşatmaz. `Ortak yan` satırlarını ölçüt adayı olarak sun ve hangisinin bilinçli olduğunu tek soruyla sor. Onaylanana kadar notlara "çıkarım, onaylanmadı" diye yaz; onaylanınca kurala çevir.

## Planlama

1. **Fikri tek cümleye indir.** "Sabır hakkında bir poster" konu adıdır. "Sabır, kimsenin görmediği bir ağırlığı taşımaktır" fikirdir.
2. **İlk akla geleni ele.** Konuyu herkesin gösterdiği nesneyi ya da kalıbı bul (kum saati, ampul, kırık kalp, gülen-ağlayan maske) ve kullanma. Elenen sahnenin parçası da gelmez: kapı elendiyse kapı kolu, kapı aralığı ve oradan sızan ışık da elenmiştir. Kullanıcı onu özellikle istediyse yeni bir anlam yükle.
3. **Fikri biçime çevir.** Fikri nesne ekleyerek değil, eldeki öğenin davranışıyla anlatmayı önce dene: kelimenin yeri, ağırlığı, boşluğu, kesilmesi, tekrar etmesi. Sahne gerekiyorsa tek nesne ya da tek figürle kur.
4. **Yöntemi fikrin fiilinden seç.** `moduller/tasarim-gozu/references/yontemler.md` dosyasını oku, üç aday çıkar, birini al. Marka ya da seri için önceki işlerin kaydı varsa oradaki yöntemi, font türünü ve kompozisyonu tekrarlama.
5. **Tek yön seç.** Kullanıcı seçenek istediyse her birinin fikri farklı olsun; aynı fikrin üç rengi seçenek değildir.
6. **Her kararın gerekçesini fikre bağla.** Gerekçesi "modern durur", "dikkat çeker", "şık" ise karar henüz verilmemiştir.

Renk, yazı, boşluk ve odak seçerken `moduller/tasarim-gozu/references/ilkeler.md` dosyasını oku.

Cevap şu parçalardan oluşur, bu sırayla:

- **Fikir:** Tek cümle.
- **Elediğim:** Üç kısa satır: elenen sahne, birinci yöntem adayı, ikinci yöntem adayı. Her satır `ne: neden` biçiminde, en çok 12 kelime.
- **Kararlar:** `Karar | Değer | Neden` tablosu. Satırları: yöntem, yerleşim ve boşluk, dev yazı, küçük yazı, renk, odak ve göz sırası; bilerek kırılan kural varsa o da. Değerler uygulanabilir olsun: konum, oran, yazı ailesi, renk kodu.
- **Yapım:** Kullanıcının programında dört ile altı numaralı adım; her adımda katman, araç ve maske türü. Program bilinmiyorsa Photoshop'a göre yaz.
- **Metin:** Görseldeki yazılar. Kullanıcının vermediği metin için yer tutucu bırak ya da "öneri" diye işaretle.
- **Bitince bak:** Bu işin en kolay bozulacağı tek nokta.
- **Dayanak:** Kullanılan not (varsa).

Eksik bilgi yönü değiştirecekse sonda tek soru sor.

Tasarım bitip kullanıcı onaylayınca, önceki işlerin kaydı tutuluyorsa yeni satırı ekle: yöntem, font türleri, teknik. Kayıt yoksa ve iş bir serinin parçasıysa kayıt açmayı tek cümleyle öner.

## Savunma ya da sunum metni

Jüriye, hocaya, müşteriye ya da portfolyoya tasarımı anlatan metin istendiğinde metni kullanıcı kendi ağzından söyler. Bu yüzden iki tür cümle vardır:

- **Niyet cümlesi** ("… için seçtim", "istedim", "bilerek", "eledim"): yalnızca kullanıcının sohbette ya da notlarında söylediği gerekçeyle kurulur.
- **Etki cümlesi:** görselden çıkan her şey böyle yazılır. "Kırmızı yalnızca dairede; göz önce oraya gidiyor." "Zemin de adamla birlikte eğiliyor."

Kullanıcının gerekçesi zayıfsa ("seviyorum", "hazırdı") onu başka bir gerekçeyle değiştirme. Seçimi olduğu gibi söyle, ardından tasarımda gördüğü işi etki cümlesiyle anlat: "Maviyi severek seçtim. Posterde yaptığı iş şu: altta zemin yok, boşluk her yerde."

Cevap şu parçalardan oluşur:

- **Metin:** Konuşma için en çok 150 kelime: fikir, onu taşıyan üç karar, biter. Müşteri itirazında doğrudan gönderilebilecek en çok 80 kelime: kaygıyı karşıla, istenen değişikliğin bedelini söyle, tek öneri sun.
- **Onayla:** Metni güçlendirecek en çok üç niyet sorusu; her birinin yanında "evet" denirse eklenecek hazır cümle. Müşteri metninde gerekmez.
- **En zor soru:** Tasarımın en zayıf yerine gelecek tek soru ve dürüst cevabı.

## Kullanıcı düzeltince

Kullanıcı bir kararı değiştirdiğinde ya da yeni bir kural söylediğinde:

1. Düzeltmeyi uygula.
2. Kapsamını ayır. "Bundan sonra", "hep", "bu markada" gibi bir söz varsa kuraldır. "Bunda büyüt" yalnızca bu iş içindir. Belirsizse yalnızca bu işe uygula ve kural olup olmadığını tek cümleyle sor.
3. Kuralsa ve klasörün talimatları not tutmaya izin veriyorsa, talimatın gösterdiği yere bir iki satırla yaz: kural, kullanıcının söylediği nedeni ve tarih. Neden söylenmediyse uydurma. Tek markaya ait kuralı genel ölçüte yazma.
4. Not tutulacak yer yoksa kuralı cevapta tek satırla ver ki kullanıcı saklayabilsin.

## Son kontrol

- Savunma metnindeki her niyet cümlesini kullanıcı gerçekten söyledi mi? Söylemediyse etki cümlesine çevir ya da `Onayla` listesine al.
- Her sorun ve her karar fikre bağlanıyor mu?
- Görselde gerçekten gördüğünü mü yazdın? Ölçmediğin oranı ya da kontrastı sayı olarak verme.
- Övgü yalnızca `Karar` ve `Dokunma` satırlarında mı?
- Bilinçli bir kırılmayı hata saymadın mı?
