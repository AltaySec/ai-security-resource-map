# Açık YZ Güvenliği Kaynak Haritası 2026

*Open AI Security Resource Map 2026* · sürüm v1.0.1 · veri anlık görüntüsü 2026-12

Kalıcı adresler: [GitHub](https://github.com/fevziegeyurtsevenler/ai-security-resource-map) · [Hugging Face](https://huggingface.co/datasets/AltaySec/ai-security-resource-map)

**Özet.** Prompt injection, jailbreak, guard modeli, ajan ve MCP verisi, araç, makale ve standartlar için sürümlü, betikle yeniden üretilebilir bir kaynak tablosu. Ad, yayımlayan, dil etiketi, boyut beyanı, kart lisansı, revizyon ve erişim tarihi kaynaktan toplanır. Tür kodu ve OWASP konu kodu ise AltaySec'in sözcük kurallarıyla atadığı alanlardır; kaynak bunları beyan etmez. Tablo bir Türkçe kapsama görünümü de verir.

**English summary.** A versioned, script-reproducible table of public AI-security resources: prompt-injection and jailbreak datasets, guard models, agent and MCP data, tools, papers and standards. Name, publisher, language tags, source-declared size, card license, revision and access date are collected from the source. The resource type and the OWASP LLM/ASI topic code are assigned by AltaySec with keyword rules; the sources do not declare them. A coverage view shows which topic and resource-type combinations carry a Turkish signal. No model or detector is run, no dataset is downloaded, and no evaluation or ranking is given. Conflict-of-interest disclosure: AltaySec sells AI-security services and products; resources published by AltaySec or its team members are flagged in `yayimlayan_altaysec`. Code: Apache-2.0. Data: CC BY 4.0.

## Neden önemli

Bağlantı listeleri çok. Onlar bağlantı verir, çoğu yorum da ekler. Bu depo başka bir iş yapar. Her kaynağı aynı alanlarla kaydeder, toplama gününü ve revizyonu yazar ve betiği açık tutar. Böylece liste her çeyrekte aynı yöntemle yenilenebilir ve iki sürüm karşılaştırılabilir.

İkinci amaç Türkçe kapsamayı görünür kılmak. Bir konuda kaynak var mı, varsa Türkçe işareti taşıyor mu? Bu soru `veri/kapsama.csv` içinde yanıtlanır.

## Yöntem

- **Başlangıç listesi.** `tohum.csv`, AltaySec'in özel kaynak kataloğundan (578 kayıt) betikle türetildi. Katalog bu depoda yok; depoda yalnız betiğin çıktısı var: kimlik, bağlantı, tür kodu ve konu kodu. Başka hiçbir alan oradan gelmez. Betik her kayıttan tek bir birincil bağlantı seçer (varsa Hugging Face ya da GitHub bağlantısı) ve şu kayıtları dışarıda bırakır:
  - 25 kayıt: kamuya açık bir kaynağa bağlanmayan iç kayıtlar.
  - 1 kayıt: ticari bir API.
  - 2 kayıt: AltaySec'in kendi ürün modeli ve bir yer tutucu satır. Bu yüzden harita AltaySec'in kendi ürün modelini kapsamaz. AltaySec'in ya da ekip üyelerinin yayımladığı açık kaynaklar tabloda yer alır ve işaretlidir.
  - 1 kayıt: tek bir kullanıcı ya da standart sitesi sayfası (kaynağın kendisi değil).
  - 23 kayıt: aynı bağlantıya düştükleri için birleştirildi.

  Sonuç 526 bağlantıdır. Toplama gününde 1'ine erişilemedi (`veri/erisilemeyen.csv`), 1'i aynı deponun yeniden adlandırılmış bağlantısı olduğu için yinelenen sayıldı. Tabloda 524 satır var.
- **Toplayıcı.** `toplayici/topla.py` kalan alanları kamuya açık kaynaklardan çeker: Hugging Face API ve kartları, GitHub API ve README, arXiv API, resmî belge sayfaları. Yalnız standart kütüphane gerekir. Veri dosyası indirilmez. Hiçbir model ya da dedektör çalıştırılmaz.
- **Arama kaynakları.** Hugging Face, GitHub, arXiv ve standart kuruluşlarının sayfaları. Bu bir tam sayım değildir. Aramalar prompt injection ve jailbreak ağırlıklıdır.
- **Boyut ve dil kaynağın beyanıdır.** Boyut yalnız kartın `size_categories` alanından gelir. `dil_kart_etiketi` kartın dil alanıdır. `dil_aciklamada_tr` kart, README, özet ya da sayfa metninde Türkçe geçişi arayan gevşek, otomatik bir işarettir. `dil_elle` elle kontrol içindir ve bu sürümde boştur. `dil_aciklamada_tr`, "Turkish", "Türkçe" ya da "Türkiye" sözcüklerinden birini arar; Türkiye'ye ilişkin sayfalar Türkçe içerik olmadan da `evet` alır.
- **Konu kodları.** OWASP LLM Top 10 2026 (LLM01-LLM10) ve OWASP Agentic Top 10 2026 (ASI01-ASI10). Atamayı AltaySec yapar. Kural, tek bir kodlayıcının yazdığı sözcük kurallarıdır (`uret_tohum.py`); başlık ve tür üzerinde çalışır, içeriğe bakmaz. Kaynak kendi konusunu beyan etmiş sayılmaz. Eşleşmeyen satırın konu alanı boştur. İki kural kodlamayı doğrudan şekillendirir:
  - Hugging Face'teki prompt injection, jailbreak ve model satırlarına başlıkta sözcük aranmadan LLM01 eklenir (PI dışı olduğu başlıkta yazanlar hariç). Bu yüzden LLM01 yoğunluğu kısmen kuralın sonucudur.
  - `mcp`, `tool poisoning` ve `skill` sözcükleri ASI04 ve ASI02'yi birlikte atar. İki konunun kapsama satırları bu yüzden aynıdır.
  - Aynı projenin GitHub ve Hugging Face kayıtları varsa kod kümesi birleştirilir. Kurum adı eşleşmesi önlenmek için `kurum/proje` biçimindeki adlarda yalnız proje kısmı aranır.
- **Çıkar beyanı.** AltaySec YZ güvenliği hizmeti ve ürünü satar. Yayımlayan ad alanı AltaySec'e, kurucusuna ya da bir ekip üyesinin hesabına ait olan satırlar `yayimlayan_altaysec = evet` ile işaretlidir.
- **Okunamayan kaynak.** HF ya da GitHub'da erişilemeyen kaynak tabloya girmez, `veri/erisilemeyen.csv` içinde HTTP koduyla ve geçici (oran sınırı, sunucu hatası) ya da kalıcı (401, 404) ayrımıyla yazılır. Aynı GitHub deposuna (ad ve revizyon aynı) giden ikinci kök bağlantı da orada `yinelenen` olarak görünür. Resmî belge sayfası okunamazsa satır elle yazılmış adla kalır.

Ayrıntı: [YONTEM.md](YONTEM.md).

## Veri sözlüğü

Tam sözlük `sema.json` içindedir. Özet:

| Alan | Anlam |
|---|---|
| `kimlik_acik` | KH-0001 biçiminde sıra kimliği. Sürümler arasında değişebilir; bağlantı esastır. |
| `ad`, `tur`, `yayimlayan` | Kaynağın adı, türü ve yayımlayanı. |
| `yayimlayan_altaysec` | AltaySec ya da ekip üyesi yayımladıysa `evet`. |
| `baglanti` | Birincil adres. |
| `dil_kart_etiketi`, `dil_aciklamada_tr`, `dil_elle` | Üç ayrı dil sütunu. Karıştırılmaz. |
| `kaynak_beyan_boyut` | Kaynağın kendi boyut beyanı. |
| `lisans_kart` | Kartın yazdığı lisans. Hüküm değildir. |
| `gecitli` | HF'de erişim onayı gerekiyor mu. |
| `son_guncelleme`, `revizyon`, `erisim_tarihi` | Kaynağın tarihi, sürüm kimliği ve toplama günü. |
| `konu_kodlari` | OWASP LLM/ASI kodları, `;` ile ayrılmış. |

Dosyalar: `veri/harita.csv`, `veri/harita.parquet`, `veri/kapsama.csv`, `veri/erisilemeyen.csv`, `veri/ham_yanit_ozeti.csv`, `tohum.csv`.

## Toplu bulgular

Aşağıdaki sayılar 2026-12 anlık görüntüsüne aittir. Konu ve tür kırılımı `veri/kapsama.csv` içindedir.

![Konu ve kaynak türü kapsaması](gorseller/kapsama.svg)

- LLM01 (prompt injection) en yoğun konudur: 524 satırın 236'sı bu kodu taşır. Veri seti satırlarının 128'i (144 içinden) ve model satırlarının 63'ü (67 içinden) LLM01'dedir. Makalelerde 30 (144), araçlarda 10 (98) satır vardır. Veri seti ve model oranının yüksekliği kısmen kodlama kuralından gelir (bkz. Yöntem) ve arama prompt injection ağırlıklıdır.
- Hassas bilgi ifşası (LLM02) için kart dil etiketinde Türkçe geçen 13 veri seti ve 1 model vardır. Bunların 9'u en fazla dört dilli karttır; geri kalanı çok dilli kartlardır. Kişisel veri ve KVKK belgeleriyle eşleşir.
- LLM04, LLM06, LLM10, ASI03, ASI05, ASI06, ASI08, ASI09 ve ASI10 kodlarında haritada veri seti, model ya da benchmark satırı görünmez. Bu konularda yalnız risk listesi (LLM04'te iki araç da), ASI07'de bir araç ve rehber vardır. Bu "dünyada yok" demek değildir. Kodlama kuralları başlıktaki sözcüğe bakar ve ASI03, ASI05, ASI08, ASI09 için kurallar hiçbir kaynak başlığıyla eşleşmemiştir; bu kodlar OWASP Agentic listesinin kendi satırından gelir. Bulgu, kural eksikliğinin ve aramanın prompt injection ağırlığının birleşik sonucudur.
- Konu kodu atanamayan 213 kaynak (%41) `kodsuz` satırında görünür; 14'ü veri seti, model ya da benchmarktır. Bu satır, konu kurallarının neyi kaçırdığını gösterir. Yukarıdaki "yok" bulguları bu kaçırmalara açıktır.
- Ajan ve MCP konularında (ASI01, ASI02, ASI04) Türkçe işaretli kaynak azdır. ASI01'de bir veri seti kart etiketiyle, bir benchmark açıklama metniyle işaretlidir; ASI02 ve ASI04'te birer veri seti kart etiketiyle işaretlidir. Kart etiketi taşıyan bu veri setlerinin kartları beş ya da daha çok dillidir.

## Görseller

Grafikler SVG dosyasıdır ve `docs/grafik/tr/` klasöründe yer alır.

![Konu kodu ve kaynak türüne göre satır sayısı](docs/grafik/tr/konu-tur-isi.svg)

![Konu koduna göre kaynak sayısı](docs/grafik/tr/konu-toplam.svg)

![Kaynak türüne göre satır sayısı](docs/grafik/tr/tur-dagilimi.svg)

## Figures

The charts are SVG files in `docs/grafik/en/`.

![Rows by topic code and source type](docs/grafik/en/konu-tur-isi.svg)

![Number of sources per topic code](docs/grafik/en/konu-toplam.svg)

![Rows by source type](docs/grafik/en/tur-dagilimi.svg)

## Sınırlar ve bilinen yanlılıklar

- Tam sayım değildir. Seçim arama kaynaklarına ve anahtar sözcüklere bağlıdır. Prompt injection ve jailbreak fazla temsil edilir.
- Konu ataması tek kodlayıcılıdır ve başlık üzerindeki sözcük kurallarıyla yapılır. Bağımsız ikinci bir kodlama ve kodlayıcılar arası uyum ölçümü yoktur. Hatalı ve eksik atama olabilir; konu yoğunluğu ve "yok" bulguları bu sınırın içinde okunmalıdır. Tür kodu da betikle atanır.
- `dil_aciklamada_tr` gevşektir. Metinde Türkçe ya da Türkiye geçişi, kaynağın Türkçe içerdiği anlamına gelmez. `dil_kart_etiketi` içinde `tr` bulunan 66 satırın 29'u beş ya da daha çok dilli karttır; kapsama dosyasındaki `tr_kart_en_cok_4_dil` sütunu bunları ayırır.
- `lisans_kart` 524 satırın 182'sinde (%35) boştur: GitHub deposunda lisans alanı yoksa, makalede ve standartta kart bulunmadığında. Boş lisans, lisansın olmadığı ya da serbest olduğu anlamına gelmez; kaynağın kendi koşuluna bakın. `revizyon` 49, `son_guncelleme` 30 satırda boştur; resmî belge sayfaları ve standart satırlarında kaynak bu bilgiyi vermez.
- Tohum listesi AltaySec'in kataloğundan türetildi (bkz. Yöntem). Katalog dışındaki kaynaklar haritada yoktur.
- `lisans_kart` kartın beyanıdır, hukuki görüş değildir. Kart ile veri dosyalarındaki lisans uyumu bu sürümde incelenmedi.
- Boyut sınıfı kaynağın beyanıdır. Doğrulanmadı.
- Bu tablo değerlendirme ya da sıralama yapmaz. Hangi kaynağın daha iyi olduğunu söylemez.
- Kaynak metinleri yeniden dağıtılmaz. Yalnız ad, bağlantı ve üst veri yer alır.
- Erişim tarihinden sonra kaynaklar değişebilir. Yanlış satır için depodaki Issues bölümünden "Satır düzeltme isteği" şablonuyla başvurun. Kaynak sahibiyseniz satırın çıkarılmasını isteyebilirsiniz.

## Tekrar üretme

```bash
# Python 3.9 veya üstü. İsteğe bağlı: pyarrow (Parquet için).
export GITHUB_TOKEN=...   # gerekli; dosyaya yazılmaz
python3 toplayici/topla.py     # veri/harita.csv, veri/harita.parquet, veri/erisilemeyen.csv, veri/ham_yanit_ozeti.csv
python3 toplayici/kapsama.py   # veri/kapsama.csv, gorseller/kapsama.svg|png (matplotlib gerekir)
python3 toplayici/kontrol.py   # şema denetimi ve proje düzeyinde kod tutarlılığı
```

**GitHub token'ı olmadan koşmayın.** Token yoksa GitHub istekleri oran sınırına takılır (HTTP 403 ve 429) ve tablo eksik çıkar: yayımlanan sürümde token'sız bir koşu 525 yerine yaklaşık 377 satır verdi. Bu yüzden `topla.py` token yokken uyarı verip durur (çıkış kodu 2); eksik tabloyu bilerek istiyorsanız `--eksik-kabul` verin. Okunamayan bağlantı oranı %5'i aşarsa betik dosyaları yazmadan durur (çıkış kodu 3). Her koşu, ham API yanıtlarının SHA-256 özetini `veri/ham_yanit_ozeti.csv` dosyasına yazar. Depodaki dosya, v1.0.1 hazırlanırken GitHub token'ıyla yapılan bir doğrulama koşusunun özetidir. Bu koşu yayımlanan tabloyu yeniden üretti: ortak 520 satırda ad, tür, bağlantı ve konu kodu aynı çıktı; yalnız 30 hücre (revizyon 10, son güncelleme 16, dil işareti 4) zamanla değişti, 4 NIST sayfası da geçici bir 503 yanıtı verdi.

Sonuç toplama gününe bağlıdır. Aynı betik başka bir günde farklı revizyonlar ve kaynaklar görebilir. `tohum.csv` üreten betik özel katalog gerektirir ve bu depoda değildir; depodaki `tohum.csv` ile `toplayici/` betikleri tabloyu yeniden üretmeye yeter.

## Lisans

- Kod: Apache-2.0 (`LICENSE`).
- Veri: CC BY 4.0 (`LICENSE-DATA`).
- Kaynak metinleri ve veri setleri bu depoda yoktur. Her kaynak kendi lisansına tabidir.

## Atıf

`CITATION.cff` dosyasına bakın.

> Yurtsevenler, F. E. (2026). *Açık YZ Güvenliği Kaynak Haritası 2026* (v1.0.1) [Veri seti]. CC BY 4.0. https://huggingface.co/datasets/AltaySec/ai-security-resource-map
