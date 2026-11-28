# Halo Competition — Inkling post-training hazırlığı

Hedef: **Best Inkling post-training** (task of choice: small-model code generation)
Görev: kısa açıklama → **tek fonksiyonluk, importsuz Python kodu**
Metrik: **pass@1** (unit test) + **format uyumu** (import yok, tek `def`)

## Durum (28 Kasım 2026)
- [x] Luma başvurusu gönderildi
- [x] 6 soru email ile gönderildi (`hello@whitecircle.com`)
- [x] Discord hesabı hazır, WARP çalışıyor
- [ ] Kabul + 6 sorunun cevabı
- [ ] GPU/API kredileri
- [ ] Eğitim → teslim

## Kurallar (ihlal edilmez)
- `eval/tasks.jsonl` **held-out** — asla eğitime girmez.
- Teacher: **Mistral API** (izinli). Çin / İsrail / Rus / OpenAI / Google modeli kullanılmaz.
- Eğitim verisi: sentetik üret → testinden geçenleri al.
- Her şey public, rerunnable, attribution'lı.

## Dosyalar
- `LAUNCH.md` — onay gelince yapılacaklar (4 değişken + komutlar + kapılar)
- `configs/sft.yaml` — Halo SFT config (model adı PLACEHOLDER)
- `scripts/gen_synthetic.py` — Mistral teacher ile veri üretimi
- `eval/tasks.jsonl` — **150 eval sorusu** (held-out, eğitime girmez)
- `eval/make_tasks.py` — 28 özgün template'den 140 varyasyon üretti (10 → 150)
- `eval/run.py` — pass@1 + format runner
- `data/provenance.md` — veri kaynak/lisans tablosu
