❯ python3 scripts/model-bench.py --url http://gx10-d2cf:8888/v1 --model qwen4-35b-a3b-dflash2

Model: qwen4-35b-a3b-dflash2 | date: 2026-12-28 16:07 | max_tokens: 4096

Medians. Total tok/s includes the wait for the first token; truncated = hit max_tokens.

| task | concurrency | tok/s per request | min-max | total tok/s | first token (s) | first answer token (s) | full response (s) | tokens | truncated |
|---|---|---|---|---|---|---|---|---|---|
| code | 1 | 99.7 | 98-108 | 99.5 | 0.09 | - | 41.2 | 4096 | 5/5 |
| fix | 1 | 120.3 | 118-125 | 118.9 | 0.11 | 2.9 | 7.4 | 909 | 0/5 |
| polish | 1 | 67.2 | 63-72 | 67.1 | 0.09 | 21.0 | 61.0 | 4096 | 4/5 |
| json | 1 | 144.0 | 143-153 | 142.7 | 0.09 | 0.6 | 9.3 | 1323 | 0/5 |
| **harmonic mean** | 1 | **99.6** | | | | | | | |
| code | 4 | 45.0 | 43-47 | 175.9 | 0.16 | - | 91.3 | 4096 | 12/12 |
| fix | 4 | 53.6 | 52-57 | 187.2 | 0.20 | 12.4 | 20.1 | 1061 | 0/12 |
| polish | 4 | 34.5 | 33-37 | 130.4 | 0.17 | 62.4 | 117.8 | 4096 | 10/12 |
| json | 4 | 62.6 | 59-64 | 243.0 | 0.17 | 0.8 | 20.9 | 1294 | 0/12 |
| **harmonic mean** | 4 | **46.6** | | | | | | | |
