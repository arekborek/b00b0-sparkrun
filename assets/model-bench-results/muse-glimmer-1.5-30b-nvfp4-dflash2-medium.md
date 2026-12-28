❯ python3 scripts/model-bench.py --url http://gx10-d2cf:8000/v1 --model muse-glimmer-1.5

Server default reasoning effort: medium ("Reasoning strength: 32" in the prompt).

Model: muse-glimmer-1.5 | date: 2026-12-28 20:00 | max_tokens: 4096

Medians. Total tok/s includes the wait for the first token; truncated = hit max_tokens.

| task | concurrency | tok/s per request | min-max | total tok/s | first token (s) | first answer token (s) | full response (s) | tokens | truncated |
|---|---|---|---|---|---|---|---|---|---|
| code | 1 | 74.7 | 64-76 | 74.4 | 0.26 | 24.2 | 46.4 | 3454 | 0/5 |
| fix | 1 | 61.2 | 49-65 | 59.3 | 0.28 | 8.8 | 9.3 | 553 | 0/5 |
| polish | 1 | 22.7 | 22-24 | 22.6 | 0.26 | 22.1 | 71.8 | 1631 | 0/5 |
| json | 1 | 78.6 | 68-80 | 77.2 | 0.26 | 13.3 | 19.0 | 1330 | 0/5 |
| **harmonic mean** | 1 | **46.2** | | | | | | | |
| code | 4 | 56.4 | 53-60 | 209.7 | 0.48 | 28.6 | 67.5 | 3890 | 2/12 |
| fix | 4 | 46.2 | 42-52 | 133.4 | 0.53 | 11.7 | 12.5 | 559 | 0/12 |
| polish | 4 | 21.5 | 21-22 | 74.9 | 0.48 | 22.7 | 72.8 | 1562 | 0/12 |
| json | 4 | 62.2 | 54-71 | 236.0 | 0.48 | 15.6 | 22.3 | 1421 | 0/12 |
| **harmonic mean** | 4 | **39.3** | | | | | | | |
