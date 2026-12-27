# Yöntem seçimi

Yöntem efekt listesinden değil, fikrin fiilinden seçilir. Fikir cümlesindeki fiili bul (gecikiyor, kopuyor, saklanıyor, ağırlaşıyor), o davranışı gösteren satırlara bak. Menü adları Photoshop'un İngilizce sürümüne göredir.

| Davranış | Yöntem | Photoshop yolu | Nerede bozulur |
|---|---|---|---|
| Kopmak, bölünmek | Kelimeyi kesip kaydırma | Smart Object kopyaları, her parçaya vector mask, parçayı kaydır | Kesik harfin okunan yerinden geçerse kelime kaybolur |
| Silinmek, unutulmak | Kelimenin zemine karışması | Layer mask üstünde dokulu fırça ya da `Blend If` ile zeminin yazının içinden çıkması | Her yer eşit silinirse kötü baskı gibi durur |
| Saklanmak, arkada kalmak | Nesnenin yazının önünden geçmesi | `Select and Mask` ile nesne, yazıya layer mask, temas yerine ayrı gölge | Saç ve kumaş kenarında hale |
| İçinde taşımak | Görüntünün harfin içinde yaşaması | Fotoğrafı yazıya clipping mask, içeride ayrı `Curves` | İnce harfte görüntü okunmaz |
| Hızlanmak, savrulmak | Yönlü iz | `Path Blur` ya da `Motion Blur`, keskin kopyayı mask ile geri getir | Bulanıklık her yöne giderse odak kaybolur |
| Gecikmek, tekrarlamak | Kayan kopyalar | Kopyala ve dönüştür, `Ctrl+Alt+Shift+T` ile yinele, opaklığı basamakla düşür | Çok kopya desene döner |
| Bozulmak, yalan söylemek | Tarama ya da sinyal kayması | `Displace` (gri PSD harita) ya da `Wave`, yalnızca bir bantta mask | Bütün yüzeyde olursa hazır "glitch" filtresi gibi |
| Çoğalmak, kitle olmak | Baskı noktası | Gri tona çevir, `Bitmap > Halftone Screen` ya da `Color Halftone`, `Multiply` | Nokta boyu yazı kalınlığına yaklaşırsa okunmaz |
| İki şey birden olmak | Çift pozlama | İki görüntü, `Screen` ya da `Lighten`, silueti layer mask ile sınırla | İkisi de ayrıntılıysa çorba olur |
| Eskimek, kopyalanmak | Fotokopi | `Threshold`, hafif `Gaussian Blur` ve yeniden `Threshold`, leke için `Blend If` | Yüzde ayrıntı kalmaz, siluet okunmalı |
| Yırtılmak, ortaya çıkmak | Kâğıt katmanı | Lasso ile düzensiz layer mask, kenara ince açık şerit, tek yönlü gölge | Her kenar aynı yırtılırsa sahte durur |
| Ağırlaşmak, çökmek | Kelimenin bükülmesi | Yazıyı Smart Object yap, `Warp` ya da `Puppet Warp` | Harf kalınlığı bozulursa font kötü görünür |
| Yokluk | Eksik parça | `Knockout` ya da vector mask ile boş bırakılan biçim | Eksik olan parça tahmin edilemezse hata sanılır |
| Bakış, izlenmek | Işıkla seçme | Channel ya da luminosity mask üstünde `Curves`, tek ışık yönü | Işık yönü sahneyle tutmazsa sahte durur |
| Düzen, kural | Yalnızca yazı ve ızgara | Efekt yok; ölçek, kesim ve boşluk | Fikir zayıfsa boş kalır |

## Aynı yere düşmemek

1. Fikrin fiiline uyan **üç ayrı satır** seç. Üçü de çalışıyorsa en az beklenenini al.
2. Önceki işlerin kaydı ya da serinin görselleri varsa orada olan yöntemi, font türünü ve kompozisyonu ele.
3. "Farklı olsun" denince gelen ilk çift de alışkanlıktır: taş ya da beton dokusu, slab ile daktilo yazısı, kabartma harf, turuncu tek nesne. Bunları ancak fikir başka türlü anlatılamıyorsa kullan.
4. Fontu kelimenin sesinden seç. Anton, Bebas Neue, Inter, Montserrat, Playfair Display, Space Grotesk ve IBM Plex Mono akla ilk gelenlerdir; birini seçiyorsan nedenini yaz. Dev kelime ile küçük yazı ayrı türden olsun.

## Yapım adımları

- Dört ile altı adım. Her adımda katman, araç ve maskenin türü yazılı: layer, clipping, vector, channel ya da `Blend If`.
- Geri alınabilir çalış: yazı ve fotoğraf Smart Object, renk Adjustment Layer, silme yerine mask.
- Sahnedeki ışık yönünü ilk adımda söyle; gölgeler ona göre kurulur.
- Doku en son, tek katmanda ve bütün işin üstünde.
