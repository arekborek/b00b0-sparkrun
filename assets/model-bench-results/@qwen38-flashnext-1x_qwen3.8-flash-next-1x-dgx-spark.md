❯ python3 scripts/model-bench.py --url http://gx10-d2cf:8000/v1 --model qwen3.8-flash-next

Model: qwen3.8-flash-next | date: 2026-12-28 22:02 | max_tokens: 4096

Medians. Total tok/s includes the wait for the first token; truncated = hit max_tokens.

| task | concurrency | tok/s per request | min-max | total tok/s | first token (s) | first answer token (s) | full response (s) | tokens | truncated |
|---|---|---|---|---|---|---|---|---|---|
| code | 1 | 71.8 | 71-74 | 71.5 | 0.20 | 7.3 | 53.9 | 3951 | 0/5 |
| fix | 1 | 66.6 | 66-71 | 65.1 | 0.27 | 7.7 | 10.8 | 745 | 0/5 |
| polish | 1 | 40.9 | 39-42 | 40.8 | 0.20 | 3.9 | 58.3 | 2350 | 0/5 |
| json | 1 | 73.7 | 70-76 | 72.7 | 0.21 | 1.7 | 15.2 | 1104 | 0/5 |
| **harmonic mean** | 1 | **59.7** | | | | | | | |
| code | 4 | 39.5 | 38-41 | 146.1 | 0.27 | 12.9 | 99.0 | 3874 | 3/12 |
| fix | 4 | 37.3 | 34-41 | 132.5 | 0.36 | 19.0 | 23.9 | 860 | 0/12 |
| polish | 4 | 23.7 | 23-25 | 87.1 | 0.27 | 6.8 | 81.3 | 1907 | 0/12 |
| json | 4 | 43.6 | 41-47 | 165.4 | 0.27 | 2.2 | 25.7 | 1108 | 0/12 |
| **harmonic mean** | 4 | **34.1** | | | | | | | |
