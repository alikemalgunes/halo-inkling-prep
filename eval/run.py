import argparse, json, os, re, subprocess, sys, tempfile

def extract_code(text):
    m = re.search(r"```(?:python)?\n(.*?)```", text or "", re.S)
    return (m.group(1) if m else text or "").strip()

def format_ok(code):
    return ("import " not in code and "from " not in code
            and len(re.findall(r"\bdef\s+\w+\s*\(", code)) == 1)

def run_one(code, tests):
    if not code:
        return False
    with tempfile.NamedTemporaryFile("w", suffix=".py", delete=False, encoding="utf-8") as f:
        f.write(code + "\n" + "\n".join(tests) + "\n")
        path = f.name
    try:
        r = subprocess.run([sys.executable, path], capture_output=True, timeout=5,
                           env={"PATH": os.environ.get("PATH", ""), "PYTHONPATH": ""})
        return r.returncode == 0
    except subprocess.TimeoutExpired:
        return False
    finally:
        os.unlink(path)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tasks", default="eval/tasks.jsonl")
    ap.add_argument("--outputs", required=True, help="JSONL: {'id': ..., 'output': ...}")
    args = ap.parse_args()

    tasks = [json.loads(l) for l in open(args.tasks, encoding="utf-8") if l.strip()]
    outputs = {}
    for l in open(args.outputs, encoding="utf-8"):
        if l.strip():
            d = json.loads(l)
            outputs[d["id"]] = d["output"]

    passed = fmt = 0
    for t in tasks:
        code = extract_code(outputs.get(t["id"], ""))
        ok_fmt = format_ok(code)
        fmt += ok_fmt
        passed += run_one(code, t["tests"])

    n = len(tasks)
    print(f"tasks={n} pass@1={passed}/{n} ({passed/n:.1%}) "
          f"format_ok={fmt}/{n} ({fmt/n:.1%})")

if __name__ == "__main__":
    main()
