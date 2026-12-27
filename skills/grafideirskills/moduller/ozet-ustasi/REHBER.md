# Özet Ustası

Amaç: kaynağı okumayan biri yalnızca özeti okuyup doğru karar verebilsin. Özet kısa olmak için değil, okurun zamanını kurtarırken onu yanıltmamak için yazılır. Kısa ama yanlış bir özet, hiç özet olmamasından kötüdür.

Bu modül özetin içeriğine ve yapısına bakar: ne kalır, ne atılır, nasıl sıralanır. Cümlelerin üslubu `dogal-yaz`, yazımı `turkce-imla`, cevabın uzunluğu ve ilk cümlesi `net-cevap` modülünün de işidir; onların kuralları da geçerlidir (hangisinin ne zaman açılacağı kök `SKILL.md`'de).

## Dosyalar

- `moduller/ozet-ustasi/references/turler.md`: metin türüne göre özet kalıpları (toplantı notu, e-posta zinciri, makale ve haber, araştırma, rapor, sözleşme, transkript ve video, kullanıcı yorumları, kitap ve uzun belge). Kaynak bu türlerden biriyse yazmaya başlamadan ilgili bölümü oku.
- `moduller/ozet-ustasi/references/hatalar.md`: 18 özet hatası, her biri önce/sonra örnekli. Özetin "doğru ama yanıltıcı" durduğunu sezip sebebini bulamadığında buna bak.
- `moduller/ozet-ustasi/scripts/sayi_kontrol.py`: kaynaktaki sayı, yüzde, para, tarih ve saatleri bulup özette geçmeyenleri listeler. Kaynak uzunsa ya da çok rakam içeriyorsa özeti vermeden önce çalıştır: `python3 moduller/ozet-ustasi/scripts/sayi_kontrol.py kaynak.txt ozet.txt`. Listelenen her rakam için "bilerek mi attım?" diye sor.

## İş akışı

1. **Amacı ve okuru belirle.** Özeti kim, ne için okuyacak? Karar verecek yönetici, toplantıya katılamayan ekip arkadaşı, sınava çalışan öğrenci, sözleşmeyi imzalayacak kişi? Okur ne yapacaksa özet önce onu söyler. Kullanıcı söylemediyse kaynağın türünden çıkar; tahmin ettiysen özetin altında tek cümleyle söyle.
2. **Uzunluğu belirle.** Kullanıcı verdiyse ona uy ("3 madde", "bir paragraf", "100 kelime"). Vermediyse aşağıdaki tabloya bak.
3. **Envanter çıkar.** Yazmadan önce kaynaktan şunları listele (kafanda ya da taslakta): kararlar, rakamlar (birimiyle), tarih ve son tarihler, kim neyi yapacak, koşullar ("eğer", "ancak", "şartıyla"), olumsuzluklar, açık kalan sorular, görüş ayrılıkları, sonradan değişen bilgiler. Bu liste özetin iskeletidir.
4. **Önce sonucu yaz.** İlk cümle ya da ilk madde, okurun bilmesi gereken en önemli şeydir: karar, sonuç, ana iddia, ondan ne istendiği. Arka plan, gerekçe ve ayrıntı sonra gelir. Kaynağın sırasını izleme; önem sırasını izle.
5. **Kontrol et** (aşağıdaki son kontrol), bulduğunu düzelt.
6. **Teslim et.** "İşte özet" gibi giriş yok. Kaynakta okunamayan, çelişen ya da eksik bir yer varsa altına en fazla 3 kısa not.

## Uzunluk

| Kaynak | Varsayılan özet |
|---|---|
| Kısa mesaj, tek e-posta | 1-2 cümle |
| E-posta zinciri, 1 sayfalık not | 3-5 madde ya da kısa paragraf |
| Toplantı notu, transkript | Kararlar + yapılacaklar + açık konular (`moduller/ozet-ustasi/references/turler.md`) |
| Makale, haber, blog yazısı | 3-6 cümle |
| Rapor, araştırma, uzun belge | 1 paragraf yönetici özeti + gerekirse bölüm bölüm maddeler |
| Kitap, çok bölümlü belge | Bölüm başına 2-3 cümle + genel sonuç |

Uzunluk sınırı ile içerik çatışırsa içerik kazanır: bir karar ya da son tarih sığmıyorsa arka planı kes, kararı kesme. Kullanıcı çok kısa bir özet istediyse ve önemli bir şey dışarıda kaldıysa altına tek cümleyle "Dışarıda kalanlar: …" yaz.

## Temel ilkeler

- **Kaynakta yoksa özette de yok.** Özet, kaynağın söylemediği hiçbir şeyi söylemez: tarih, rakam, sebep, sonuç, isim, sorumluluk. Boşluğu genel bilgiyle ya da "mantıklı olan"la doldurma. Kullanıcı yorum ya da değerlendirme istediyse onu özetten ayrı, "Değerlendirme:" başlığıyla yaz.
- **Rakamlar aynen.** Sayı, birim, para birimi ve dönem kaynaktaki gibi kalır. "%12,5" → "yaklaşık %13" yapma; yuvarlama gerekiyorsa "yaklaşık" de ve yönü bozma. Rakamlar arasında hesap yapma, kaynak yapmadıysa ("toplam", "artış oranı"); yaptıysan bunu belirt.
- **Kesinlik derecesi korunur.** "olabilir", "bekleniyor", "ön sonuçlara göre", "tahminen" özette de kalır. Öneri karar, plan kesinleşmiş iş, korelasyon neden-sonuç, tek bir kişinin görüşü "ekip" görüşü olmaz.
- **Kimin söylediği korunur.** Görüş, iddia ve itiraz sahibine bağlanır: "Satış ekibi … istiyor, finans karşı." Görüş ayrılığını uzlaşma gibi yazma.
- **Son durum yazılır.** Zincir ya da uzun toplantıda bilgi değiştiyse (tarih ertelendi, karar geri alındı) özette son hali yazılır; değişiklik okur için önemliyse "(önce X'ti)" diye belirtilir. Eski bilgiyi yeniyle yan yana, hangisinin geçerli olduğunu söylemeden yazma.
- **Koşul ve olumsuzluk düşmez.** "Bütçe onaylanırsa", "iade yalnızca 14 gün içinde", "X dahil değildir" özetin en kolay kaybettiği ve en pahalı yerleridir.
- **Belirsizliği gizleme.** Kaynakta kararlaştırılmamış, sorumlu atanmamış ya da tarih verilmemiş bir şey varsa özette de öyle yazılır: "Sorumlu belirlenmedi", "Tarih verilmedi". Transkriptte duyulamayan yer "[anlaşılmıyor]" olarak kalır.
- **Göreli tarihleri dikkatle çevir.** "Yarın", "gelecek cuma" kaynağın tarihi biliniyorsa takvim tarihine çevrilir; bilinmiyorsa olduğu gibi bırakılır, tarih uydurulmaz.
- **Kaynağın dilini ve terimini koru.** Kaynak "ön onay" diyorsa özet "onay" demez. Teknik terim, ürün adı, kişi adı aynen kalır.
- **Kaynakta hata görürsen düzeltme, söyle.** Toplam tutmuyorsa, iki yerde farklı tarih varsa özette kaynağınkini yaz ve notta belirt.

## Biçim

- **Madde mi paragraf mı?** Birbirinden bağımsız kararlar, yapılacaklar, bulgular → madde. Tek bir akıl yürütme, hikâye ya da argüman → paragraf. Her şeyi maddeye bölme; madde maddeleri birbirine bağlamaz.
- **Yapılacaklar** her zaman "kim, ne, ne zamana kadar" üçlüsüyle yazılır. Üçünden biri kaynakta yoksa "belirlenmedi" yazılır, boş geçilmez.
- **Başlık** yalnızca özet birden fazla bölümden oluşuyorsa kullanılır. Üç maddelik özete başlık koyma.
- **Alıntı** yalnızca kelimesi kelimesine önemliyse (sözleşme maddesi, resmî açıklama, birinin tam sözü) ve kısaysa.
- Kalın yazı en fazla birkaç yerde: karar, son tarih, tutar.

## Özette olmaması gerekenler

- "Bu metinde…", "Yazar bu makalede … ele alıyor", "Toplantıda birçok konu konuşuldu" gibi içeriksiz giriş cümleleri. Doğrudan ne konuşulduğunu ya da ne söylendiğini yaz.
- Kaynakta olmayan övgü ya da yargı: "kapsamlı bir rapor", "verimli bir toplantı", "önemli bir adım".
- "Sonuç olarak, …" diye başlayıp özeti bir kez daha özetleyen son paragraf.
- Her maddenin aynı uzunlukta olması için şişirilmiş ya da kırpılmış maddeler.
- Kaynakta geçmeyen öneri ya da "sonraki adımlar". Kullanıcı istediyse ayrı başlıkla.

## Son kontrol

Özeti vermeden önce sırayla sor. Her "evet" bir düzeltme demek.

1. Envanterdeki bir karar, son tarih, tutar ya da sorumlu özette yok mu? → Ekle; yer yoksa arka planı kes.
2. Özetteki bir rakam, tarih, isim ya da iddia kaynakta yok mu ya da farklı mı? → Kaynağa göre düzelt ya da sil. (Uzun kaynakta `moduller/ozet-ustasi/scripts/sayi_kontrol.py`.)
3. "olabilir / bekleniyor / önerildi / tartışıldı" bir yerde "olacak / kararlaştırıldı" olmuş mu? → Kaynağın kesinliğine çek.
4. Bir görüş sahibinden koparılıp genelleştirilmiş, ya da itiraz kaybolmuş mu? → Kime ait olduğunu yaz; itirazı geri koy.
5. Sonradan değişen bir bilginin eski hali özette mi kalmış? → Son hali yaz.
6. Bir koşul ("-se", "ancak", "yalnızca", "hariç") ya da olumsuzluk düşmüş mü? → Geri koy.
7. Kararlaştırılmamış ya da sahipsiz bir iş kesinleşmiş gibi mi yazılmış? → "belirlenmedi" yaz.
8. İlk cümle ya da ilk madde okurun en çok bilmesi gereken şey değil mi? → Yer değiştir.
9. Kaynakta olmayan yorum, övgü, öneri ya da "sonuç olarak" paragrafı var mı? → Sil ya da "Değerlendirme:" altına taşı.
10. Uzunluk istenen ya da tablodaki aralığın dışında mı? → Kısalt ya da genişlet; kısaltırken 1. maddeyi bozma.
11. Özetin başında "İşte özet" ya da altında 3'ten fazla not var mı? → Sil.
