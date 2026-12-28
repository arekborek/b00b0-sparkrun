❯ python3 scripts/model-bench.py --url http://gx10-d2cf:8000/v1

Model: muse-glimmer-1.5 | date: 2026-12-28 14:50 | max_tokens: 4096

Medians. Total tok/s includes the wait for the first token; truncated = hit max_tokens.

| task | concurrency | tok/s per request | min-max | total tok/s | first token (s) | first answer token (s) | full response (s) | tokens | truncated |
|---|---|---|---|---|---|---|---|---|---|
| code | 1 | 43.8 | 41-54 | 43.7 | 0.25 | - | 93.8 | 4096 | 5/5 |
| fix | 1 | 49.6 | 47-53 | 49.0 | 0.26 | 21.9 | 22.3 | 1111 | 0/5 |
| polish | 1 | 25.9 | 24-27 | 25.9 | 0.25 | 55.9 | 135.8 | 3519 | 2/5 |
| json | 1 | 79.7 | 73-86 | 78.8 | 0.26 | 17.7 | 22.1 | 1719 | 0/5 |
| **harmonic mean** | 1 | **42.5** | | | | | | | |
| code | 4 | 37.7 | 34-41 | 140.9 | 0.38 | - | 109.1 | 4096 | 12/12 |
| fix | 4 | 45.8 | 40-50 | 151.4 | 0.44 | 18.2 | 19.1 | 892 | 0/12 |
| polish | 4 | 27.4 | 23-31 | 98.5 | 0.39 | 116.3 | 146.9 | 3766 | 4/12 |
| json | 4 | 63.2 | 58-69 | 231.4 | 0.39 | 20.4 | 27.9 | 1748 | 0/12 |
| **harmonic mean** | 4 | **39.7** | | | | | | | |
