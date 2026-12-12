# Açık YZ Güvenliği Kaynak Haritası 2026

*Open AI Security Resource Map 2026* · sürüm v1.0.0 · veri anlık görüntüsü 2026-12

**Özet.** Prompt injection, jailbreak, guard modeli, ajan ve MCP verisi, araç, makale ve standartlar için sürümlü, betikle yeniden üretilebilir bir kaynak tablosu. Her satır kaynağın kendi beyanına dayanır: ad, tür, yayımlayan, dil etiketi, boyut beyanı, kart lisansı, revizyon, erişim tarihi ve OWASP konu kodu. Tablo bir Türkçe kapsama görünümü de verir.

**English summary.** A versioned, script-reproducible table of public AI-security resources: prompt-injection and jailbreak datasets, guard models, agent and MCP data, tools, papers and standards. Each row records only source-level facts (name, type, publisher, language tags, source-declared size, card license, revision, access date, OWASP LLM/ASI topic code). A coverage view shows which topic and resource-type combinations carry a Turkish signal. No model or detector is run, no dataset is downloaded, and no evaluation or ranking is given. Conflict-of-interest disclosure: AltaySec sells AI-security services and products; resources published by AltaySec or its team members are flagged in `yayimlayan_altaysec`. Code: Apache-2.0. Data: CC BY 4.0.

## Neden önemli

Bağlantı listeleri çok. Onlar bağlantı verir, çoğu yorum da ekler. Bu depo başka bir iş yapar. Her kaynağı aynı alanlarla kaydeder, toplama gününü ve revizyonu yazar ve betiği açık tutar. Böylece liste her çeyrekte aynı yöntemle yenilenebilir ve iki sürüm karşılaştırılabilir.

İkinci amaç Türkçe kapsamayı görünür kılmak. Bir konuda kaynak var mı, varsa Türkçe işareti taşıyor mu? Bu soru `veri/kapsama.csv` içinde yanıtlanır.

## Yöntem

- **Başlangıç listesi.** `tohum.csv` elle derlendi: kimlik, bağlantı, tür kodu ve konu kodu. Başka hiçbir alan oradan gelmez.
- **Toplayıcı.** `toplayici/topla.py` kalan alanları kamuya açık kaynaklardan çeker: Hugging Face API ve kartları, GitHub API ve README, arXiv API, resmî belge sayfaları. Yalnız standart kütüphane gerekir. Veri dosyası indirilmez. Hiçbir model ya da dedektör çalıştırılmaz.
- **Arama kaynakları.** Hugging Face, GitHub, arXiv ve standart kuruluşlarının sayfaları. Bu bir tam sayım değildir. Aramalar prompt injection ve jailbreak ağırlıklıdır.
- **Boyut ve dil kaynağın beyanıdır.** Boyut yalnız kartın `size_categories` alanından gelir. `dil_kart_etiketi` kartın dil alanıdır. `dil_aciklamada_tr` kart, README, özet ya da sayfa metninde Türkçe geçişi arayan gevşek, otomatik bir işarettir. `dil_elle` elle kontrol içindir ve bu sürümde boştur.
- **Konu kodları.** OWASP LLM Top 10 2026 (LLM01-LLM10) ve OWASP Agentic Top 10 2026 (ASI01-ASI10). Atamayı AltaySec yapar. Başlık ve tür üzerinde sözcük kurallarıyla verilir. Kaynak kendi konusunu beyan etmiş sayılmaz. Eşleşmeyen satırın konu alanı boştur.
- **Çıkar beyanı.** AltaySec YZ güvenliği hizmeti ve ürünü satar. Yayımlayan ad alanı `altaysec`, `fevziegeyurtsevenler` ya da `3nesdeniz` olan satırlar `yayimlayan_altaysec = evet` ile işaretlidir.
- **Okunamayan kaynak.** HF ya da GitHub'da erişilemeyen kaynak tabloya girmez, `veri/erisilemeyen.csv` içinde yazılır. Resmî belge sayfası okunamazsa satır elle yazılmış adla kalır.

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

Dosyalar: `veri/harita.csv`, `veri/harita.parquet`, `veri/kapsama.csv`, `veri/erisilemeyen.csv`, `tohum.csv`.

## Toplu bulgular

Bu bölüm sayı vermez. Sayılar tarihli olarak `veri/kapsama.csv` içindedir.

![Konu ve kaynak türü kapsaması](gorseller/kapsama.svg)

- Kaynak türlerinin çoğu prompt injection (LLM01) konusunda toplanır. Veri seti, model, benchmark, araç, makale, risk listesi ve kaynak listesi bu konuda bulunur.
- Hassas bilgi ifşası (LLM02) için Türkçe kart etiketli veri seti ve model vardır. Kişisel veri ve KVKK belgeleriyle eşleşir.
- Şu konu kodlarında haritada veri seti, model ya da benchmark yoktur: LLM04, LLM06, LLM10, ASI03, ASI05, ASI06, ASI07, ASI08, ASI09. Bu konularda yalnız standart, risk listesi, araç ya da rehber satırı görünür. Bu "dünyada yok" demek değildir. Haritada yok demektir. Kodlama sözcük kurallarına dayanır ve arama prompt injection ağırlıklıdır.
- Ajan ve MCP konularında (ASI01, ASI02, ASI04) Türkçe işaretli kaynak azdır.
- Konu kodu atanamayan kaynaklar ayrı bir satırda (`kodsuz`) görünür. Bu satır, konu kurallarının neyi kaçırdığını gösterir.

## Sınırlar ve bilinen yanlılıklar

- Tam sayım değildir. Seçim arama kaynaklarına ve anahtar sözcüklere bağlıdır. Prompt injection ve jailbreak fazla temsil edilir.
- Konu ataması tek kaynaklıdır ve sözcük kurallarıyla yapılır. Bağımsız ikinci bir kodlama yoktur. Hatalı atama olabilir.
- `dil_aciklamada_tr` gevşektir. Metinde Türkçe geçişi, kaynağın Türkçe içerdiği anlamına gelmez.
- `lisans_kart` kartın beyanıdır, hukuki görüş değildir. Kart ile veri dosyalarındaki lisans uyumu bu sürümde incelenmedi.
- Boyut sınıfı kaynağın beyanıdır. Doğrulanmadı.
- Bu tablo değerlendirme ya da sıralama yapmaz. Hangi kaynağın daha iyi olduğunu söylemez.
- Kaynak metinleri yeniden dağıtılmaz. Yalnız ad, bağlantı ve üst veri yer alır.
- Erişim tarihinden sonra kaynaklar değişebilir. Yanlış satır için depodaki Issues bölümünden "Satır düzeltme isteği" şablonuyla başvurun. Kaynak sahibiyseniz satırın kaldırılmasını isteyebilirsiniz.

## Tekrar üretme

```bash
# Python 3.9 veya üstü. İsteğe bağlı: pyarrow (Parquet için).
export GITHUB_TOKEN=...   # isteğe bağlı; oran sınırını yükseltir, dosyaya yazılmaz
python3 toplayici/topla.py     # veri/harita.csv, veri/harita.parquet, veri/erisilemeyen.csv
python3 toplayici/kapsama.py   # veri/kapsama.csv, gorseller/kapsama.svg|png (matplotlib gerekir)
```

Sonuç toplama gününe bağlıdır. Aynı betik başka bir günde farklı revizyonlar ve kaynaklar görebilir.

## Lisans

- Kod: Apache-2.0 (`LICENSE`).
- Veri: CC BY 4.0 (`LICENSE-DATA`).
- Kaynak metinleri ve veri setleri bu depoda yoktur. Her kaynak kendi lisansına tabidir.

## Atıf

`CITATION.cff` dosyasına bakın.

> Yurtsevenler, F. E. (2026). *Açık YZ Güvenliği Kaynak Haritası 2026* (v1.0.0) [Veri seti]. CC BY 4.0.
