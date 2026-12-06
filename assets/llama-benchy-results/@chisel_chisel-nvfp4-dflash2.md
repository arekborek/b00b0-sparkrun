❯ uvx llama-benchy \
  --base-url http://gx10-d2cf:4000/v1 \
  --model unsloth/Qwen3.8-27B-NVFP4 \
  --concurrency 1 4
llama-benchy (0.4.0)
Date: 2026-12-05 17:29:41
Benchmarking model: unsloth/Qwen3.8-27B-NVFP4 at http://gx10-d2cf:4000/v1
Concurrency levels: [1, 4]
Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
Loading text from cache: /Users/arek/.cache/llama-benchy/cc6a0b5782734ee3b9069aa3b64cc62c.txt
Total tokens available in text corpus: 144480
Warming up...
Warmup (User only) complete. Delta: 9 tokens (Server: 30, Local: 21)
Warmup (System+Probe) complete. Delta: 14 tokens (Server: 36, Local context: 21, Probe: 1)

Running coherence test...
Coherence test PASSED.
Measuring latency using mode: api...
Average latency (api): 4.22 ms
Running test: pp=2048, tg=32, depth=0, concurrency=1
  Warmup (batch size 1)...
  Run 1/3 (batch size 1)...
  Run 2/3 (batch size 1)...
  Run 3/3 (batch size 1)...
Running test: pp=2048, tg=32, depth=0, concurrency=4
  Warmup (batch size 4)...
  Run 1/3 (batch size 4)...
  Run 2/3 (batch size 4)...
  Run 3/3 (batch size 4)...
Printing results in MD format:



| model                     |        test |    t/s (total) |      t/s (req) |      peak t/s |   peak t/s (req) |       ttfr (ms) |    est_ppt (ms) |   e2e_ttft (ms) |
|:--------------------------|------------:|---------------:|---------------:|--------------:|-----------------:|----------------:|----------------:|----------------:|
| unsloth/Qwen3.8-27B-NVFP4 | pp2048 (c1) | 2261.14 ± 3.02 | 2261.14 ± 3.02 |               |                  |   910.26 ± 1.07 |   906.03 ± 1.07 |   910.26 ± 1.07 |
| unsloth/Qwen3.8-27B-NVFP4 |   tg32 (c1) |   38.10 ± 5.45 |   38.10 ± 5.45 |  39.33 ± 5.62 |     39.33 ± 5.62 |                 |                 |                 |
| unsloth/Qwen3.8-27B-NVFP4 | pp2048 (c4) | 1795.95 ± 2.27 |  453.16 ± 6.44 |               |                  | 4526.38 ± 63.45 | 4522.15 ± 63.45 | 4526.38 ± 63.45 |
| unsloth/Qwen3.8-27B-NVFP4 |   tg32 (c4) |   82.90 ± 5.70 |   25.92 ± 3.58 | 105.33 ± 3.86 |     27.56 ± 3.78 |                 |                 |                 |

llama-benchy (0.4.0)
date: 2026-12-05 17:29:41 | latency mode: api

~ took 34s 
❯ uvx llama-benchy \
  --base-url http://gx10-d2cf:4000/v1 \
  --model unsloth/Qwen3.8-27B-NVFP4 \
  --concurrency 1 4
llama-benchy (0.4.0)
Date: 2026-12-05 17:30:31
Benchmarking model: unsloth/Qwen3.8-27B-NVFP4 at http://gx10-d2cf:4000/v1
Concurrency levels: [1, 4]
Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
Loading text from cache: /Users/arek/.cache/llama-benchy/cc6a0b5782734ee3b9069aa3b64cc62c.txt
Total tokens available in text corpus: 144480
Warming up...
Warmup (User only) complete. Delta: 9 tokens (Server: 30, Local: 21)
Warmup (System+Probe) complete. Delta: 14 tokens (Server: 36, Local context: 21, Probe: 1)

Running coherence test...
Coherence test PASSED.
Measuring latency using mode: api...
Average latency (api): 4.15 ms
Running test: pp=2048, tg=32, depth=0, concurrency=1
  Warmup (batch size 1)...
  Run 1/3 (batch size 1)...
  Run 2/3 (batch size 1)...
  Run 3/3 (batch size 1)...
Running test: pp=2048, tg=32, depth=0, concurrency=4
  Warmup (batch size 4)...
  Run 1/3 (batch size 4)...
  Run 2/3 (batch size 4)...
  Run 3/3 (batch size 4)...
Printing results in MD format:



| model                     |        test |    t/s (total) |      t/s (req) |      peak t/s |   peak t/s (req) |       ttfr (ms) |    est_ppt (ms) |   e2e_ttft (ms) |
|:--------------------------|------------:|---------------:|---------------:|--------------:|-----------------:|----------------:|----------------:|----------------:|
| unsloth/Qwen3.8-27B-NVFP4 | pp2048 (c1) | 2251.97 ± 5.24 | 2251.97 ± 5.24 |               |                  |   914.03 ± 2.12 |   909.88 ± 2.12 |   914.03 ± 2.12 |
| unsloth/Qwen3.8-27B-NVFP4 |   tg32 (c1) |   39.35 ± 4.03 |   39.35 ± 4.03 |  40.62 ± 4.16 |     40.62 ± 4.16 |                 |                 |                 |
| unsloth/Qwen3.8-27B-NVFP4 | pp2048 (c4) | 1794.38 ± 5.33 |  452.74 ± 6.57 |               |                  | 4530.50 ± 64.45 | 4526.35 ± 64.45 | 4530.50 ± 64.45 |
| unsloth/Qwen3.8-27B-NVFP4 |   tg32 (c4) |   83.27 ± 2.07 |   27.06 ± 3.61 | 106.67 ± 6.13 |     28.06 ± 3.85 |                 |                 |                 |

llama-benchy (0.4.0)
date: 2026-12-05 17:30:31 | latency mode: api

~ took 32s 
❯ 