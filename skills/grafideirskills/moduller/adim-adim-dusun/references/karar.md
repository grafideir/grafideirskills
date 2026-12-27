# Karar ve seçenek karşılaştırma

"Hangisini seçeyim?", "A mı B mi?", "bu mantıklı mı?", "kiralamak mı almak mı?" türü sorular için. Amaç kullanıcının yerine karar vermek değil, kararı neyin belirlediğini görünür kılmak ve eldeki bilgiyle en makul seçeneği söylemek.

## Yöntem

1. **Hedefi netleştir.** Kullanıcı neyi en çok istiyor: en ucuz, en hızlı, en az risk, en esnek? Söylemediyse sorudan çıkar ve "Varsayım:" diye yaz. Hedef belirsiz ve sonucu tersine çeviriyorsa tek bir soruyla sor.
2. **Seçenekleri listele.** Kullanıcının saydıkları + atlanmış olabilecekler:
   - Hiçbir şey yapmamak / mevcut durumu korumak.
   - Beklemek (karar ertelenince ne kaybedilir, ne kazanılır?).
   - İkisini birleştirmek ya da önce küçük bir deneme.
   Yeni seçeneği en fazla bir cümleyle an; asıl karşılaştırmayı kullanıcının seçenekleriyle yap.
3. **Ölçütleri belirle.** 3-6 ölçüt yeter: maliyet (bugün ve toplam), süre, risk, geri dönülebilirlik, esneklik, kullanıcının belirttiği öncelikler. Hangisinin daha önemli olduğunu kullanıcının sözlerinden çıkar; çıkaramıyorsan eşit ağırlık ver ve bunu söyle.
4. **Her seçeneği her ölçütte değerlendir.** Mümkünse rakamla (toplam maliyet, ay, %); değilse "daha iyi / aynı / daha kötü". Rakamlar tahminse tahmin olduğunu yaz. Bilmediğin bir fiyatı, faizi, kuralı uydurma.
5. **Eşiği bul.** Kararı tersine çeviren koşul nedir? "Bu evde 6 yıldan fazla kalacaksan almak daha ucuz; daha kısa kalacaksan kiralamak." Bu cümle çoğu zaman tablodan daha değerlidir.
6. **Öneri ver.** Eldeki bilgiyle hangi seçenek, neden (en fazla 2-3 gerekçe), ve hangi bilgi gelirse fikrin değişir. Kullanıcı yalnızca karşılaştırma istediyse öneriyi tek cümleyle sınırla ya da hiç verme.

## Şablon

> **Öneri:** B, çünkü … (Varsayım: …)
>
> | Ölçüt | A | B |
> |---|---|---|
> | Toplam maliyet (3 yıl) | … | … |
> | Risk | … | … |
> | Geri dönülebilirlik | … | … |
>
> **Fikrimi değiştirecek olan:** … olursa A daha iyi.

İki seçenek ve iki ölçüt varsa tablo yerine iki cümle yeterli.

## Sık hatalar

- **Tek ölçüte bakmak.** Yalnızca ilk fiyatı karşılaştırıp bakım, vergi, kur riski, zaman maliyetini atlamak. Toplam maliyeti ve süreyi hesapla.
- **Batık maliyet.** Geçmiş harcamayı kararın içine katmak (`moduller/adim-adim-dusun/references/tuzaklar.md` 24).
- **Fırsat maliyetini unutmak.** Peşinata yatırılan paranın başka yerde getireceği, bir işe harcanan zamanın başka işten götürdüğü.
- **Geri dönülemezliği eşit tartmak.** Geri alınabilen bir kararı hızlı, geri alınamayanı yavaş ver. Geri dönülebilir seçeneğin değeri tabloda ayrı bir ölçüttür.
- **Seçeneği kişiselleştirmemek.** "Genelde kiralamak daha mantıklıdır" cevabı kullanıcının süresi, bütçesi, riski karşısında yanlış olabilir. Eşiği kullanıcının rakamlarıyla ver.
- **Sahte kesinlik.** Belirsiz bir gelecek (kur, faiz, fiyat artışı) varken tek bir rakamla "X daha kârlı" demek. Belirsiz kalemi iki senaryoyla (iyimser/kötümser) göster.
- **Sahte denge.** Bir seçenek açıkça daha iyiyken "ikisinin de artıları eksileri var" diye kaçmak. Kanıt bir yönü gösteriyorsa söyle.
- **Kullanıcının belirttiği önceliği ezmek.** Kullanıcı "risk istemiyorum" dediyse en yüksek getirili seçeneği önerme.
- **Önerinin dayandığı varsayımı gizlemek.** Öneri bir varsayıma dayanıyorsa o varsayım cevapta görünür.
