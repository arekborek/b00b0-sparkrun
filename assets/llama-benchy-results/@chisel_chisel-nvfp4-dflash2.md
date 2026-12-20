❯ uvx llama-benchy \
  --base-url http://gx10-d2cf:4000/v1 \
  --model unsloth/Qwen3.8-27B-NVFP4 \
  --concurrency 1 4
Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
llama-benchy (0.4.0)
Date: 2026-12-20 17:19:21
Benchmarking model: unsloth/Qwen3.8-27B-NVFP4 at http://gx10-d2cf:4000/v1
Concurrency levels: [1, 4]
Saved text to cache: /home/neo/.cache/llama-benchy/cc6a0b5782734ee3b9069aa3b64cc62c.txt
Total tokens available in text corpus: 144494
Warming up...
Warmup (User only) complete. Delta: 9 tokens (Server: 30, Local: 21)
Warmup (System+Probe) complete. Delta: 14 tokens (Server: 36, Local context: 21, Probe: 1)

Running coherence test...
Coherence test PASSED.
Measuring latency using mode: api...
Average latency (api): 2.81 ms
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
| unsloth/Qwen3.8-27B-NVFP4 | pp2048 (c1) | 2274.36 ± 4.72 | 2274.36 ± 4.72 |               |                  |   903.58 ± 1.93 |   900.77 ± 1.93 |   903.58 ± 1.93 |
| unsloth/Qwen3.8-27B-NVFP4 |   tg32 (c1) |  37.24 ± 10.60 |  37.24 ± 10.60 | 38.68 ± 10.75 |    38.68 ± 10.75 |                 |                 |                 |
| unsloth/Qwen3.8-27B-NVFP4 | pp2048 (c4) | 1807.37 ± 3.26 |  455.93 ± 6.55 |               |                  | 4497.81 ± 64.03 | 4495.00 ± 64.03 | 4497.81 ± 64.03 |
| unsloth/Qwen3.8-27B-NVFP4 |   tg32 (c4) |   86.85 ± 1.14 |   28.95 ± 5.18 | 107.33 ± 4.50 |     30.17 ± 5.24 |                 |                 |                 |

llama-benchy (0.4.0)
date: 2026-12-20 17:19:21 | latency mode: api
❯ uvx llama-benchy \
  --base-url http://gx10-d2cf:4000/v1 \
  --model unsloth/Qwen3.8-27B-NVFP4 \
  --concurrency 1 4
Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
llama-benchy (0.4.0)
Date: 2026-12-20 17:20:04
Benchmarking model: unsloth/Qwen3.8-27B-NVFP4 at http://gx10-d2cf:4000/v1
Concurrency levels: [1, 4]
Loading text from cache: /home/neo/.cache/llama-benchy/cc6a0b5782734ee3b9069aa3b64cc62c.txt
Total tokens available in text corpus: 144480
Warming up...
Warmup (User only) complete. Delta: 9 tokens (Server: 30, Local: 21)
Warmup (System+Probe) complete. Delta: 14 tokens (Server: 36, Local context: 21, Probe: 1)

Running coherence test...
Coherence test PASSED.
Measuring latency using mode: api...
Average latency (api): 2.69 ms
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



| model                     |        test |    t/s (total) |      t/s (req) |     peak t/s |   peak t/s (req) |       ttfr (ms) |    est_ppt (ms) |   e2e_ttft (ms) |
|:--------------------------|------------:|---------------:|---------------:|-------------:|-----------------:|----------------:|----------------:|----------------:|
| unsloth/Qwen3.8-27B-NVFP4 | pp2048 (c1) | 2249.17 ± 2.18 | 2249.17 ± 2.18 |              |                  |   913.25 ± 0.58 |   910.56 ± 0.58 |   913.25 ± 0.58 |
| unsloth/Qwen3.8-27B-NVFP4 |   tg32 (c1) |   35.70 ± 6.69 |   35.70 ± 6.69 | 35.79 ± 8.14 |     35.79 ± 8.14 |                 |                 |                 |
| unsloth/Qwen3.8-27B-NVFP4 | pp2048 (c4) | 1796.44 ± 1.05 |  453.18 ± 6.58 |              |                  | 4524.95 ± 64.13 | 4522.26 ± 64.13 | 4524.95 ± 64.13 |
| unsloth/Qwen3.8-27B-NVFP4 |   tg32 (c4) |   82.04 ± 1.26 |   23.68 ± 1.85 | 94.00 ± 4.90 |     24.67 ± 2.53 |                 |                 |                 |

llama-benchy (0.4.0)
date: 2026-12-20 17:20:04 | latency mode: api
