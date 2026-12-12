# Yöntem notları

## Satır nasıl oluşur

1. `tohum.csv` bir kaynak için dört alan taşır: `kimlik_acik`, `baglanti`, `tur_kodu`, `konu_kodlari`.
2. Toplayıcı bağlantının türüne göre kamuya açık API'yi çağırır.
   - Hugging Face: `/api/datasets|models|spaces/<kimlik>` ve `README.md`. Alınanlar: ad, yayımlayan, kart lisansı, dil etiketleri, boyut sınıfı, geçit durumu, son değişiklik tarihi, revizyon (commit kimliği).
   - GitHub: `/repos/<sahip>/<depo>`, varsayılan dal commit kimliği ve README. Lisans alanı GitHub'ın depo üst verisidir.
   - arXiv: toplu `id_list` sorgusu, istekler arasında üç saniye. Başlık, ilk yazar, son güncelleme tarihi, sürüm. Özet yalnız Türkçe geçişi için taranır, saklanmaz.
   - Resmî belge sayfaları: sayfa başlığı ve `Last-Modified`. Okunamayan sayfa için `toplayici/elle_adlar.csv` içindeki resmî ad kullanılır.
3. Kaynak bulunamazsa (404, 401) satır tabloya girmez ve `veri/erisilemeyen.csv` içine yazılır.

## Tür kodları

`veri_seti`, `model`, `benchmark`, `arac`, `makale`, `rehber`, `risk_listesi`, `standart_cerceve`, `kaynak_listesi`.

## Konu kodları

Konu kodu atamasını AltaySec yapar. Başlık ve tür üzerindeki sözcük kurallarına dayanır. Bir kaynağın birden çok kodu olabilir. OWASP LLM Top 10 2026 ve Agentic Top 10 2026 belgelerinin kendisi tüm kodlarını taşır. Eşleşmeyen kaynakta alan boştur.

## Dil sütunları

- `dil_kart_etiketi`: kartın `language` alanı.
- `dil_aciklamada_tr`: kart, README, özet ya da sayfa metninde "Turkish", "Türkçe", "Türkiye" gibi bir geçiş.
- `dil_elle`: elle kontrol sonucu için ayrılmıştır. v1.0.0'da boştur.

Üçü karıştırılmaz. Kapsama görünümü ilk ikisinden birinin bulunmasını "Türkçe işareti" sayar.

## Yapılmayanlar

Veri dosyası indirilmez. Satır sayılmaz. Hiçbir model ya da dedektör çalıştırılmaz. Kaynakların kalitesi, güvenliği ya da ticari kullanıma uygunluğu hakkında hüküm verilmez.
