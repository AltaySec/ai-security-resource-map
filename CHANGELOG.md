# Değişiklik günlüğü

## v1.0.1 (veri anlık görüntüsü 2026-12)

Kaynak ve yöntem düzeltmeleri. Veri toplama günü değişmedi.

- Özet ve English summary: konu ve tür kodlarının kaynak beyanı olmadığı, AltaySec'in sözcük kurallarıyla atandığı yazıldı.
- Başlangıç listesinin "elle derlendi" değil, özel katalogdan betikle türetildiği; dışlanan kayıtlar ve sayıları yazıldı.
- Kodlama: `cascad` kuralı ASI10'dan ASI08'e alındı; `rogue` kuralı kurum adına değil proje adına bakar. `rogue-security` kaynakları (KH-0320, KH-0492) ASI10 yerine LLM01 aldı. ASI03, ASI05, ASI08, ASI09 için kurallar eklendi. Aynı projenin GitHub ve HF kayıtlarının kodları birleştirildi (wildguard, llmail-inject-challenge, PIGuard, MSB).
- Yinelenen kayıt: KH-0235 (InjecGuard bağlantısı, PIGuard'a yönlenen aynı depo) KH-0053 ile birleştirildi; 525 satır 524 oldu.
- Toplu bulgular sayılarla yeniden yazıldı (LLM01 yoğunluğu, "yok" bulguları, kodsuz satırlar). Türkçe kart etiketi sayımına çok dilli kart ayrımı (`tr_kart_en_cok_4_dil`) eklendi.
- `topla.py`: GITHUB_TOKEN yoksa durur; okunamayan oran %5'i aşarsa dosya yazmadan durur; `erisilemeyen.csv` HTTP kodu ve geçici/kalıcı ayrımı taşır; ham yanıt özeti kaydedilir (v1.0.1 doğrulama koşusu yayımlanan tabloyu yeniden üretti: ortak 520 satırda ad, tür, bağlantı ve konu kodu aynı); aynı depoya giden kök bağlantılar tekilleştirilir.
- `toplayici/kontrol.py` ve `veri/ham_yanit_ozeti.csv` eklendi: şema denetimi ve proje düzeyinde kod tutarlılığı. Boş `lisans_kart`, `revizyon` ve `son_guncelleme` değerlerinin anlamı README'ye yazıldı.
- README, CITATION.cff ve veri kartına kalıcı adresler eklendi.

## v1.0.0 (veri anlık görüntüsü 2026-12)

- İlk sürüm. Kaynak düzeyinde olgular: ad, tür, yayımlayan, bağlantı, dil etiketleri, kaynağın beyan ettiği boyut, kart lisansı, revizyon, erişim tarihi, OWASP konu kodu.
- `veri/kapsama.csv` ve kapsama görseli.
- Toplayıcı (`toplayici/`) yalnız standart kütüphane kullanır.
- Bu sürümde yok: kart ile dosya lisans uyumu, koşul ifadesi sütunları, elle dil kontrolü sonucu (`dil_elle` boş).
