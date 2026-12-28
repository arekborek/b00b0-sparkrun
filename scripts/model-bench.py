#!/usr/bin/env python3
"""Compare local models on real tasks. Python standard library only.

python3 scripts/model-bench.py --url http://gx10-d2cf:8000/v1 [--model NAME] [--runs 5] [--concurrency 1 4]

Sampling settings are the server's defaults. Speed only: answers are not checked for quality.
"""
import argparse, json, math, statistics as st, time, urllib.request
from collections import namedtuple
from concurrent.futures import ThreadPoolExecutor

CODE = """def merge(a, b):
    out = []
    while a and b:
        out.append(a.pop(0) if a[0] < b[0] else b.pop(0))
    return out
"""
TASKS = {
    "code": "Write a Python LRU cache class with a TTL per entry, type hints and pytest tests.",
    "fix": "Fix the bugs in this function, keep the inputs unchanged, and return the full corrected code:\n" + CODE,
    "polish": "Napisz po polsku szczegółowy opis, jak działa kompresja plików ZIP. Bez list, sam ciągły tekst.",
    "json": "Return only a JSON array of 15 fictional employees with fields id, name, role, city, salary, skills.",
}

# first: first token of any kind; answer: first token after the reasoning, None if the answer never started
Result = namedtuple("Result", "first answer tokens start end speed truncated")

def call(url, model, prompt, max_tokens, key, tag):
    body = {"model": model, "stream": True, "stream_options": {"include_usage": True}, "max_tokens": max_tokens,
            "messages": [{"role": "user", "content": f"[{tag}] {prompt}"}]}
    req = urllib.request.Request(url + "/chat/completions", json.dumps(body).encode(),
                                 {"Content-Type": "application/json", "Authorization": "Bearer " + key})
    start, first, answer, tokens, finish = time.perf_counter(), None, None, 0, None
    with urllib.request.urlopen(req, timeout=900) as r:
        for line in r:
            if not line.startswith(b"data: ") or b"[DONE]" in line:
                continue
            d = json.loads(line[6:])
            if d.get("usage"):
                tokens = d["usage"]["completion_tokens"]
            choice = (d.get("choices") or [{}])[0]
            delta = choice.get("delta") or {}
            finish = choice.get("finish_reason") or finish
            if first is None and any(delta.get(k) for k in ("content", "reasoning_content", "reasoning")):
                first = time.perf_counter()
            if answer is None and (delta.get("content") or "").strip():
                answer = time.perf_counter()
    end = time.perf_counter()
    if first is None or tokens < 2:
        raise RuntimeError("no streamed tokens or no usage data returned")
    return Result(first - start, answer and answer - start, tokens, start, end, (tokens - 1) / (end - first), finish == "length")

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--url", required=True); p.add_argument("--model"); p.add_argument("--key", default="dummy")
    p.add_argument("--runs", type=int, default=5, help="requests per task (at least 3 rounds are run)")
    p.add_argument("--max-tokens", type=int, default=4096)
    p.add_argument("--concurrency", type=int, nargs="+", default=[1, 4])
    a = p.parse_args(); a.url = a.url.rstrip("/")
    if not a.model:
        req = urllib.request.Request(a.url + "/models", headers={"Authorization": "Bearer " + a.key})
        a.model = json.load(urllib.request.urlopen(req, timeout=20))["data"][0]["id"]
    print(f"Model: {a.model} | date: {time.strftime('%Y-%m-%d %H:%M')} | max_tokens: {a.max_tokens}\n")
    print("Medians. Total tok/s includes the wait for the first token; truncated = hit max_tokens.\n")
    print("| task | concurrency | tok/s per request | min-max | total tok/s | first token (s) | first answer token (s) | full response (s) | tokens | truncated |")
    print("|---|---|---|---|---|---|---|---|---|---|")
    call(a.url, a.model, "Say hi.", 64, a.key, "warmup")
    for c in a.concurrency:
        every = []
        for name, prompt in TASKS.items():
            res, totals = [], []
            for _ in range(max(3, math.ceil(a.runs / c))):
                with ThreadPoolExecutor(c) as ex:
                    out = list(ex.map(lambda i: call(a.url, a.model, prompt, a.max_tokens, a.key, f"{time.time_ns()}-{i}"), range(c)))
                res += out
                totals.append(sum(o.tokens for o in out) / (max(o.end for o in out) - min(o.start for o in out)))
            sp = [o.speed for o in res]; every.append(st.median(sp))
            answers = [o.answer for o in res if o.answer is not None]
            print(f"| {name} | {c} | {st.median(sp):.1f} | {min(sp):.0f}-{max(sp):.0f} | {st.median(totals):.1f} | {st.median(o.first for o in res):.2f} "
                  f"| {f'{st.median(answers):.1f}' if answers else '-'} | {st.median(o.end - o.start for o in res):.1f} "
                  f"| {st.median(o.tokens for o in res):.0f} | {sum(o.truncated for o in res)}/{len(res)} |", flush=True)
        print(f"| **harmonic mean** | {c} | **{st.harmonic_mean(every):.1f}** | | | | | | | |", flush=True)

if __name__ == "__main__":
    main()
