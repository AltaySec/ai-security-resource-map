# Yöntem notları

## Satır nasıl oluşur

0. Başlangıç listesi elle yazılmadı. AltaySec'in özel kaynak kataloğundan (578 kayıt) betikle türetildi; katalog bu depoda yok. Betik, her kayıttan bir birincil bağlantı seçer ve kamuya açık bir kaynağa bağlanmayan 25 iç kaydı, bir ticari API kaydını, AltaySec'in kendi ürün modelini ve bir yer tutucu satırı dışarıda bırakır. Bir kullanıcı sayfası ya da standart sitesi sayfası (1 kayıt) ile aynı bağlantıya düşen 23 kayıt da elenir. Kalan 526 bağlantı toplayıcıya girer. Kendi ürününün dışarıda bırakılması kapsamı etkiler: harita AltaySec'in ürün modelini içermez.
1. `tohum.csv` bir kaynak için dört alan taşır: `kimlik_acik`, `baglanti`, `tur_kodu`, `konu_kodlari`.
2. Toplayıcı bağlantının türüne göre kamuya açık API'yi çağırır.
   - Hugging Face: `/api/datasets|models|spaces/<kimlik>` ve `README.md`. Alınanlar: ad, yayımlayan, kart lisansı, dil etiketleri, boyut sınıfı, geçit durumu, son değişiklik tarihi, revizyon (commit kimliği).
   - GitHub: `/repos/<sahip>/<depo>`, varsayılan dal commit kimliği ve README. Lisans alanı GitHub'ın depo üst verisidir.
   - arXiv: toplu `id_list` sorgusu, istekler arasında üç saniye. Başlık, ilk yazar, son güncelleme tarihi, sürüm. Özet yalnız Türkçe geçişi için taranır, saklanmaz.
   - Resmî belge sayfaları: sayfa başlığı ve `Last-Modified`. Okunamayan sayfa için `toplayici/elle_adlar.csv` içindeki resmî ad kullanılır.
3. Kaynak bulunamazsa (404, 401) satır tabloya girmez ve `veri/erisilemeyen.csv` içine HTTP koduyla yazılır. Oran sınırı ve sunucu hataları `gecici`, 401 ve 404 gibi kodlar `kalici` olarak etiketlenir. Aynı GitHub deposuna (ad ve revizyon aynı) giden ikinci kök bağlantı `yinelenen` olarak yazılır ve tabloya girmez.
4. GITHUB_TOKEN yoksa toplayıcı durur (çıkış kodu 2); okunamayan bağlantı oranı %5'i aşarsa dosya yazmadan durur (çıkış kodu 3). Her koşuda ham yanıtların SHA-256 özeti `veri/ham_yanit_ozeti.csv` dosyasına yazılır.

## Tür kodları

`veri_seti`, `model`, `benchmark`, `arac`, `makale`, `rehber`, `risk_listesi`, `standart_cerceve`, `kaynak_listesi`.

## Konu kodları

Konu kodu atamasını AltaySec yapar; tek kodlayıcıdır ve ikinci bir kodlama yoktur. Atama başlık ve tür üzerindeki sözcük kurallarına dayanır; içeriğe bakılmaz. Kurallar: MCP ve tool poisoning için ASI04 ve ASI02 birlikte; dolaylı enjeksiyon ve ajan ele geçirme için ASI01; aşırı yetki için LLM03; kişisel veri için LLM02; sistem istemi sızıntısı için LLM08; zehirleme ve arka kapı için LLM05; RAG ve gömme için LLM09; tedarik zinciri için LLM04; kaynak tüketimi için LLM06; yanlış bilgi için LLM07; çıktı işleme için LLM10; bellek için ASI06; ajanlar arası iletişim için ASI07; kontrolden çıkan ajan için ASI10; zincirleme hata için ASI08; ayrıcalık için ASI03; kod çalıştırma için ASI05; insan-ajan güveni için ASI09. HF'deki prompt injection, jailbreak ve model satırlarına ayrıca LLM01 verilir. `kurum/proje` biçimli adlarda yalnız proje kısmı aranır; aynı projenin GitHub ve HF kaydı varsa kod kümeleri birleştirilir. ASI03, ASI05, ASI08 ve ASI09 kuralları bu sürümde hiçbir kaynak başlığıyla eşleşmedi. Bir kaynağın birden çok kodu olabilir. OWASP LLM Top 10 2026 ve Agentic Top 10 2026 belgelerinin kendisi tüm kodlarını taşır. Eşleşmeyen kaynakta alan boştur.

## Dil sütunları

- `dil_kart_etiketi`: kartın `language` alanı.
- `dil_aciklamada_tr`: kart, README, özet ya da sayfa metninde "Turkish", "Türkçe", "Türkiye" gibi bir geçiş.
- `dil_elle`: elle kontrol sonucu için ayrılmıştır. v1.0.1'de boştur.

Üçü karıştırılmaz. Kapsama görünümü ilk ikisinden birinin bulunmasını "Türkçe işareti" sayar.

## Yapılmayanlar

Veri dosyası indirilmez. Satır sayılmaz. Hiçbir model ya da dedektör çalıştırılmaz. Kaynakların kalitesi, güvenliği ya da ticari kullanıma uygunluğu hakkında hüküm verilmez.
