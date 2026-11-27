"""Mistral API ile 'problem -> importsuz tek fonksiyon' verisi uretir.
Kredi / base netlesince calistir. Cikti: data/train.raw.jsonl
Sonrasinda her ornegi eval/run.py mantigiyla test et, gecenleri al.
"""
import argparse, json, os, requests

URL = "https://api.mistral.ai/v1/chat/completions"
MODEL = "mistral-large-latest"  # kredi kapsamindaki model netlesince guncelle

SYSTEM = (
    "You write short Python coding tasks with solutions. "
    "The solution must be ONE function, no imports, no explanation. "
    "Return JSON only: {\"prompt\": str, \"code\": str, \"tests\": [str, str, str]}"
)

def call(prompt):
    r = requests.post(
        URL,
        headers={"Authorization": "Bearer " + os.environ["MISTRAL_API_KEY"]},
        json={"model": MODEL, "messages": [
            {"role": "system", "content": SYSTEM},
            {"role": "user", "content": prompt},
        ]},
        timeout=60,
    )
    r.raise_for_status()
    return r.json()["choices"][0]["message"]["content"]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=2000)
    ap.add_argument("--out", default="data/train.raw.jsonl")
    args = ap.parse_args()

    topics = ["lists", "strings", "dicts", "numbers", "simple algorithms"]
    with open(args.out, "w", encoding="utf-8") as f:
        for i in range(args.n):
            topic = topics[i % len(topics)]
            raw = call(f"Create one short coding task about {topic}. Difficulty: easy/medium/hard mix.")
            try:
                d = json.loads(raw.strip().strip("`"))
                f.write(json.dumps(d, ensure_ascii=False) + "\n")
            except Exception:
                continue  # bozuk cikti atla; filtre asagida

if __name__ == "__main__":
    main()
