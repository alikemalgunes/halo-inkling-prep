# LAUNCH — onay/cevap gelir gelmez

## 1) Doldurulacak 4 değişken (email/Discord'dan gelir)
```text
BASE_MODEL=      # exact HF checkpoint ID (ör. thinkingmachines/...)
HALO_VERSION=    # istenen Halo sürümü
IMAGE=           # hopper | blackwell
GPU_CLAIM=       # kredi claim linki / hangi partner
```

## 2) Komut sırası
```bash
docker pull public.ecr.aws/whitecircle/halo:$IMAGE
halo launch --list
# configs/sft.yaml içinde model_name_or_path = $BASE_MODEL yap
halo launch sft configs/sft.yaml --dry_run
halo launch sft configs/sft.yaml
python eval/run.py --tasks eval/tasks.jsonl --outputs outputs/model_outputs.jsonl
```

## 3) Kapılar — geçmeden ilerleme
- **G0:** 4 değişken doldu mu? Hayır → eğitime başlama.
- **G1:** `--dry_run` hatasız mı?
- **G2:** Base model eval'de %40-70 mi? → devam. %85+ ise → task dilimini değiştir.
- **G3:** 10 örnekli toy run'da loss düşüyor mu?
- **G4:** Tam eğitim (1.500-3.000 sentetik, filtreli).
- **G5:** **8 Aralık scope freeze** — yeni fikir yok, sadece teslim.

## 4) Inkling 2 notları
- NVFP4/MXFP8 expert'ler **frozen**; LoRA attention; **EP≥2**.
- Online GRPO / weight push **yok**; track rules üstünlük sağlar.
- GGUF desteklenmez — HF SafeTensors checkpoint kullan.

## 5) Teslim (10 Aralık 20:00 GMT+3 — teyit bekleniyor)
public repo + config + recipe + model + results + write-up + licenses + attribution
