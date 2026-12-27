# Grafideir Skills

Claude için Türkçe yazma, düşünme, anlatma ve tasarım becerileri. 19 modül tek bir skill'de: `SKILL.md` isteği okur, işe uyan modülü açar, gerisini yüklemez.

## Modüller

| Modül | Ne yapar |
|---|---|
| **Yazma** | |
| `dogal-yaz` | Yapay zekâ kalıplarından arınmış, doğal metin yazar ve düzeltir; marka gönderisi ve kaynaklı bilgi gönderisi hazırlar |
| `turkce-imla` | TDK kurallarına göre yazım ve noktalama düzeltir |
| `iyi-eposta` | Konusu, isteği ve hitabı net e-posta yazar |
| `ikna-et` | Teklif, başvuru, itiraz ve dilekçe yazar |
| `iyi-ceviri` | İngilizce-Türkçe çeviriyi çeviri gibi durmadan yapar |
| `ozet-ustasi` | Rakam, karar ve koşul kaybetmeden özetler |
| `toplanti-notu` | Dağınık nottan karar ve görev listesi çıkarır |
| `sade-anlat` | Hukuki, tıbbi ve resmî metni sadeleştirir |
| **Düşünme** | |
| `adim-adim-dusun` | Hesap ve mantık sorularını adım adım çözüp kontrol eder |
| `karar-ver` | Seçenekleri tartar, tek bir öneri verir |
| `plan-yap` | Hedefi eldeki zamana sığan bir plana çevirir |
| `veri-yorumla` | Tablo ve istatistiği abartmadan yorumlar |
| `dogru-bilgi` | Kaynak ve rakam uydurmayı önler, tahmini işaretler |
| `durust-geri-bildirim` | Boş övgü olmadan, çözüm önererek eleştirir |
| `iyi-soru-sor` | Ne zaman sorulacağını, ne zaman ilerleneceğini belirler |
| **Anlatma** | |
| `egit-ve-ogret` | Konuyu seviyeye göre örnekle öğretir |
| `kod-acikla` | Kodu, hatayı ve komutu yazılımcı olmayana anlatır |
| `net-cevap` | Cevabı ilk cümlede verir, fazlasını atar |
| **Tasarım** | |
| `tasarim-gozu` | Afiş, poster, kapak ve logoyu fikre göre planlar, değerlendirir, savunma metnini yazar; varsa senin notlarındaki ölçüte uyar |

## Kurulum

**Claude Code:** `skills/grafideirskills` klasörünü kişisel skill klasörüne kopyala.

PowerShell:

```powershell
git clone https://github.com/grafideir/grafideirskills.git
New-Item -ItemType Directory -Force "$HOME\.claude\skills" | Out-Null
Copy-Item -Recurse grafideirskills\skills\grafideirskills "$HOME\.claude\skills\"
```

macOS ve Linux:

```bash
git clone https://github.com/grafideir/grafideirskills.git
mkdir -p ~/.claude/skills
cp -r grafideirskills/skills/grafideirskills ~/.claude/skills/
```

**Claude uygulaması:** `skills/grafideirskills` klasörünü zip yap ve skill ayarlarından yükle.

Modüllerden birini daha önce ayrı skill olarak kurduysan onu kapat; yoksa aynı işte ikisi birden devreye girebilir.

## Yapı

```
skills/grafideirskills/
  SKILL.md                 ortak kurallar ve yönlendirme
  moduller/<modül>/
    REHBER.md              modülün iş akışı ve son kontrolü
    references/            ayrıntılı kurallar ve örnekler
    scripts/               kontrol betikleri (9 modülde, Python 3)
```

## Üçüncü taraf

`dogal-yaz` modülünün kalıp listesi, MIT lisanslı [humanizer](https://github.com/blader/humanizer) çalışmasından uyarlandı. Lisans metni: [THIRD_PARTY_LICENSE](skills/grafideirskills/moduller/dogal-yaz/THIRD_PARTY_LICENSE).

## Lisans

Bu repo [MIT lisansı](LICENSE) ile yayımlanır.
