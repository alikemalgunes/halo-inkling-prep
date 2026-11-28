# Veri kaynakları / lisanslar

| Kaynak | Tür | Lisans | Versiyon | Kullanım |
|---|---|---|---|---|
| `eval/tasks.jsonl` (150 görev; 28 özgün template × 5 varyasyon, `eval/make_tasks.py`) | eval | özgün | 28.11.2026 | **sadece test**, eğitime girmez |
| Mistral API (teacher) | sentetik eğitim | provider terms | netleşecek | problem→çözüm üretimi |
| Halo | framework | Halo License (Apache-2.0 + supplemental) | netleşecek | post-training |
| Inkling base | model | track rules | netleşecek | eğitilen model |

Kural: hidden eval yok, private/şirket verisi yok, lisanssız veri yok.
Üretilen her çözüm kendi testiyle doğrulanır; geçmeyenler eğitime alınmaz.
