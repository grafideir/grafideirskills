# Toplantı Notu

Amaç: dağınık bir toplantı notunu, okuyan herkesin iki dakikada "ne kararlaştırıldı, kim neyi ne zamana kadar yapacak, ne açıkta kaldı" sorularına cevap bulabileceği bir belgeye çevirmek. Toplantıda olmayan biri bu notu okuyup işine dönebilmeli.

İyi toplantı notu, toplantının özeti değildir; sonucudur. Kimin ne dediği değil, ne çıktığı yazılır. Konuşmanın sırası değil, kararın son hali yazılır.

Bu modül notun yapısına ve doğruluğuna bakar. Üslup `dogal-yaz`, yazım `turkce-imla`, uzunluk `net-cevap`, uzun metin özeti `ozet-ustasi` modülünün de işidir; onların kuralları da geçerlidir (hangisinin ne zaman açılacağı kök `SKILL.md`'de).

## Dosyalar

- `moduller/toplanti-notu/references/bicimler.md`: toplantı türüne göre (ekip/proje, müşteri görüşmesi, birebir, yönetim/resmî tutanak, aile/apartman/dernek, yazışma zinciri) şablonlar ve takip e-postası şablonu. Tür belliyse yazmadan önce ilgili bölüme bak.
- `moduller/toplanti-notu/references/hatalar.md`: karar ile öneriyi ayırma işaretleri, belirsiz görev kalıpları ve düzeltilmiş halleri, önce/sonra örnekler. Yazdıktan sonra son kontrolde kullan.
- `moduller/toplanti-notu/scripts/gorev_kontrol.py`: çıktıdaki görev tablosunda sorumlusu ya da tarihi boş, göreli tarihli ("cuma", "haftaya"), belirsiz fiilli ("bakılacak", "ilgilenilecek") ya da birden fazla sorumlusu olan satırları ve kaynakta geçmeyen sayıları bulur. Kod çalıştırma aracı varsa uzun notlarda çalıştır: `python3 moduller/toplanti-notu/scripts/gorev_kontrol.py kaynak.txt cikti.md`.

## İş akışı

1. **Bağlamı çıkar.** Toplantının konusu, tarihi, katılımcılar. Tarih yazmıyorsa ve mesajdan çıkmıyorsa uydurma; "Tarih: belirtilmedi" yaz. Katılımcılar yalnızca notta adı geçenlerdir.
2. **Notu baştan sona oku, sonra yaz.** Toplantıda karar sık değişir: "perşembe diyelim" denir, on dakika sonra "yok, pazartesi olsun" denir. Yazmaya ilk geçişte başlarsan eski kararı yazarsın. Her konu için son söyleneni esas al.
3. **Her cümleyi bir kutuya koy.** Notun her parçası şunlardan biridir:
   - **Karar:** üzerinde anlaşılmış, değişmeyecekmiş gibi konuşulan şey ("tamam, böyle yapıyoruz", "onaylandı", "X'te anlaştık", itiraz edilmemiş net bir yön).
   - **Görev:** birinin yapacağı somut iş ("ben hallederim", "Ayşe teklifi gönderecek", "şunu biri araştırsın").
   - **Açık konu:** tartışılmış ama bağlanmamış şey, cevabı beklenen soru, "sonra konuşalım", "düşünelim", "bakarız".
   - **Bilgi:** karar ya da iş olmayan ama işe yarayan bir veri (rakam, durum, tarih). Yalnızca kararı ya da görevi anlamak için gerekiyorsa yazılır.
   - **Gürültü:** sohbet, şaka, tekrar, teknik aksaklık ("sesim geliyor mu"). Yazılmaz.
4. **Görevleri tamamla.** Her görevde üç şey olur: ne (fiille başlayan, bitince "bitti" denebilecek iş), kim (tek kişi), ne zaman (tarih). Notta olmayanı uydurma: sorumlusu söylenmediyse "Sorumlu: belirlenmedi", tarihi söylenmediyse "Tarih: belirtilmedi" yaz ve bunları en alttaki "Netleştirilmesi gerekenler" bölümüne de ekle.
5. **Göreli tarihleri çevir.** Toplantının tarihi biliniyorsa "cuma", "haftaya salı", "ay sonu" gibi ifadeleri gerçek tarihe çevir ve günü de yaz: "20 Aralık Cuma". Toplantı tarihi bilinmiyorsa ifadeyi olduğu gibi bırak, tırnak içinde: "\"cuma\"" ve netleştirilmesi gerekenlere ekle. Kendi bugününü toplantı tarihi sanma.
6. **Yaz** (aşağıdaki biçim), **kontrol et** (son kontrol), sonra teslim et.

## Cevabın biçimi

Varsayılan şablon. Tür özelse `moduller/toplanti-notu/references/bicimler.md`'deki şablonu kullan.

```
## <Toplantının konusu> (<tarih ya da "tarih belirtilmedi">)
Katılımcılar: <adlar>

### Kararlar
1. <karar, tek cümle, bilgisi tam: rakam, tarih, ad>

### Görevler
| # | Görev | Sorumlu | Tarih |
|---|---|---|---|
| 1 | <fiille başlayan iş> | <tek ad> | <tarih> |

### Açık konular
- <bağlanmamış konu> (<kim karar verecek ya da ne bekleniyor, biliniyorsa>)

### Netleştirilmesi gerekenler
- <eksik sorumlu, eksik tarih, çelişki: notta ne yazıyorsa o>
```

- Sıra her zaman: kararlar, görevler, açık konular, netleştirilmesi gerekenler. Okuyan önce sonucu görür.
- Boş bölüm yazılmaz. Açık konu yoksa "Açık konular" başlığı da yoktur. Hiç karar çıkmadıysa bunu tek cümleyle söyle: "Bu toplantıda karar alınmadı."
- Özet paragrafı varsayılan değildir. Kullanıcı isterse ya da not çok uzunsa (ör. bir saatlik döküm) başlığın altına en fazla üç cümle eklenir.
- Kim ne dedi yazılmaz; kim ne yapacak yazılır. Konuşmacıyı yalnızca bir kararın ya da itirazın sahibi önemliyse an ("Müşteri bütçenin 250 bini geçmeyeceğini söyledi").
- Notun dilinde yaz. İngilizce döküm verilip Türkçe not istenmediyse İngilizce yaz.
- Kullanıcı takip e-postası isterse `moduller/toplanti-notu/references/bicimler.md`'deki şablonu kullan; e-posta da aynı kararları ve görevleri taşır, yeni bilgi eklemez.

## Kurallar

- **Uydurma yok.** Sorumlu, tarih, rakam, karar: notta yoksa çıktıda da yok. Görev için "mantıklı" bir sorumlu seçme ("satışla ilgili, o halde Mehmet"). Boş bırak ve netleştirilmesi gerekenlere yaz. Bu modülün en önemli kuralı budur: yanlış yazılmış bir sorumlu, boş bırakılmış bir sorumludan daha zararlıdır, çünkü kimse sormaz.
- **Öneri karar değildir.** "Belki fiyatı artırırız", "bence şöyle olmalı", "bir düşünelim", "olabilir" karar değildir; açık konudur. Biri önerdi, kimse itiraz etmedi ve konu kapandıysa karar sayılabilir; emin değilsen açık konuya yaz ve "karara bağlandığı net değil" de.
- **Son hal yazılır.** Bir karar toplantı içinde değiştiyse yalnızca son hali yazılır. Değişiklik önemliyse (ör. bütçe düşürüldü) karar cümlesinde bir yan cümleyle söylenebilir: "Lansman 15 Ocak'a ertelendi (ilk plan 8 Ocak'tı)."
- **Görev yapılabilir olmalı.** "Pazarlamaya bakılacak", "fiyatlarla ilgilenilecek", "takip edilecek" görev değildir. Ne yapılacağını yaz: "Üç rakibin fiyat listesini tabloya çıkar." Notta işin ne olduğu gerçekten belirsizse belirsiz olduğunu söyle, uydurma.
- **Tek sorumlu.** "Ekip", "herkes", "Ali ve Ayşe" sorumlu değildir. Notta iki kişi adı geçiyorsa ve hangisinin sürükleyeceği belli değilse ikisini de yaz ama netleştirilmesi gerekenlere ekle: "Görev 3'ün sorumlusu Ali mi Ayşe mi?"
- **"Ben" kim?** Dökümde "ben hallederim" diyenin adı belliyse sorumlu odur. Notu kullanıcı tutmuşsa ve "ben" yazıyorsa sorumluya "Sen (notu tutan)" yaz; adını biliyorsan adını yaz.
- **Rakamlar birebir.** Bütçe, adet, yüzde, tarih, saat notta nasılsa öyle. Yuvarlama, toplama ya da birim çevirme yapma; yaptıysan söyle.
- **Çelişkiyi çözme, göster.** Notun iki yerinde farklı rakam ya da tarih varsa ve hangisinin son olduğu anlaşılmıyorsa birini seçme. İkisini de yaz ve netleştirilmesi gerekenlere ekle.
- **Hassas konular.** Notta kişisel, sağlık, maaş, performans ya da çatışma bilgisi varsa notu kim okuyacak, ona göre düşün: herkese gidecek bir tutanağa birebir görüşmedeki kişisel ayrıntı yazılmaz. Emin değilsen ayrıntıyı nötr yaz ("Ayşe'nin izin talebi konuşuldu") ve kullanıcıya bir cümleyle not düş.
- **Yorum ekleme.** Toplantının iyi geçip geçmediği, kimin haklı olduğu, "verimli bir toplantıydı" gibi değerlendirmeler nota girmez. Kullanıcı ayrıca isterse ayrı bir başlık altında, notun dışında söylenir.
- **Kısa not kısa kalır.** Beş satırlık bir not için dört başlıklı belge kurulmaz; iki karar ve üç görev düz bir liste olarak yazılabilir. Biçim, içeriğe hizmet eder.

## Son kontrol

Teslimden önce sırayla sor. Her "evet" bir düzeltme demek.

1. Notta adı geçmeyen bir sorumlu, söylenmemiş bir tarih ya da kaynakta olmayan bir rakam var mı? → Sil, "belirlenmedi" yaz, netleştirilmesi gerekenlere ekle.
2. Kararlar arasında "düşünelim", "belki", "olabilir", "bence" ile söylenmiş bir öneri var mı? → Açık konuya taşı.
3. Toplantı içinde değişen bir karar ilk haliyle mi yazılmış? → Son hali yaz.
4. Fiilsiz ya da "bakılacak", "ilgilenilecek", "takip edilecek" gibi belirsiz bir görev var mı? → Somut işe çevir ya da belirsizliği yaz.
5. Bir görevin birden fazla sorumlusu ya da "ekip", "herkes" gibi bir sorumlusu var mı? → Teke indir ya da netleştirilmesi gerekenlere ekle.
6. Göreli tarih ("cuma", "haftaya") toplantı tarihi bilindiği halde çevrilmemiş mi, ya da toplantı tarihi bilinmediği halde tahminle çevrilmiş mi? → Düzelt.
7. Notta geçen bir görev ya da karar çıktıda unutulmuş mu? → Notu bir kez daha baştan sona tara, her "yapacak", "hallederim", "anlaştık", "tamam" ifadesini çıktıda bul.
8. Boş bölüm, sohbet, değerlendirme ya da "kim ne dedi" anlatımı var mı? → Sil.
9. Kişisel ya da hassas bir ayrıntı, notu okuyacak herkesin görmemesi gereken bir yerde mi? → Nötrleştir ve kullanıcıya söyle.
