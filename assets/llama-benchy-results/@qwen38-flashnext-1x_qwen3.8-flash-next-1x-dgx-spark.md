❯ uvx llama-benchy \
  --base-url http://gx10-d2cf:8000/v1 \
  --model qwen3.8-flash-next \
  --concurrency 1 4
llama-benchy (0.4.0)
Date: 2026-12-28 20:35:47
Benchmarking model: qwen3.8-flash-next at http://gx10-d2cf:8000/v1
Concurrency levels: [1, 4]
Error loading tokenizer 'qwen3.8-flash-next': qwen3.8-flash-next is not a local folder and is not a valid model identifier listed on 'https://huggingface.co/models'
If this is a private repository, make sure to pass a token having permission to this repo either by logging in with `hf auth login` or by passing `token=<your_token>` (lightweight tokenizer error: 401 Client Error. (Request ID: Root=1-6b32ba14-714471d91dbfe2223c3db899;153ad18f-fc1b-40b5-8944-ca309caa155b)

Repository Not Found for url: https://huggingface.co/qwen3.8-flash-next/resolve/main/tokenizer.json.
Please make sure you specified the correct `repo_id` and `repo_type`.
If you are trying to access a private or gated repo, make sure you are authenticated and your token has the required permissions.
For more details, see https://huggingface.co/docs/huggingface_hub/authentication
Invalid username or password.)
Falling back to 'gpt2' tokenizer as approximation.
Loading text from cache: /home/neo/.cache/llama-benchy/cc6a0b5782734ee3b9069aa3b64cc62c.txt
Total tokens available in text corpus: 159385
Warming up...
Warmup (User only) complete. Delta: 8 tokens (Server: 30, Local: 22)
Warmup (System+Probe) complete. Delta: 13 tokens (Server: 36, Local context: 22, Probe: 1)

Running coherence test...
Coherence test PASSED.
Measuring latency using mode: api...
Average latency (api): 2.67 ms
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



| model              |        test |      t/s (total) |       t/s (req) |       peak t/s |   peak t/s (req) |        ttfr (ms) |     est_ppt (ms) |    e2e_ttft (ms) |
|:-------------------|------------:|-----------------:|----------------:|---------------:|-----------------:|-----------------:|-----------------:|-----------------:|
| qwen3.8-flash-next | pp2048 (c1) |  1940.14 ± 30.76 | 1940.14 ± 30.76 |                |                  |   929.99 ± 23.19 |   927.33 ± 23.19 |   929.99 ± 23.19 |
| qwen3.8-flash-next |   tg32 (c1) |     52.59 ± 2.27 |    52.59 ± 2.27 |   54.29 ± 2.34 |     54.29 ± 2.34 |                  |                  |                  |
| qwen3.8-flash-next | pp2048 (c4) | 2610.03 ± 183.50 |  667.43 ± 53.66 |                |                  | 2811.18 ± 198.22 | 2808.52 ± 198.22 | 2811.18 ± 198.22 |
| qwen3.8-flash-next |   tg32 (c4) |   128.34 ± 44.58 |    36.45 ± 7.74 | 147.95 ± 27.27 |     38.12 ± 6.93 |                  |                  |                  |

llama-benchy (0.4.0)
date: 2026-12-28 20:35:47 | latency mode: api

❯ uvx llama-benchy \
  --base-url http://gx10-d2cf:8000/v1 \
  --model qwen3.8-flash-next \
  --concurrency 1 4
llama-benchy (0.4.0)
Date: 2026-12-28 20:36:14
Benchmarking model: qwen3.8-flash-next at http://gx10-d2cf:8000/v1
Concurrency levels: [1, 4]
Error loading tokenizer 'qwen3.8-flash-next': qwen3.8-flash-next is not a local folder and is not a valid model identifier listed on 'https://huggingface.co/models'
If this is a private repository, make sure to pass a token having permission to this repo either by logging in with `hf auth login` or by passing `token=<your_token>` (lightweight tokenizer error: 401 Client Error. (Request ID: Root=1-6b32ba2e-005a14787259a8cb5e02cafe;26dc1ec7-2695-4f51-8f7d-311ebb98c9e2)

Repository Not Found for url: https://huggingface.co/qwen3.8-flash-next/resolve/main/tokenizer.json.
Please make sure you specified the correct `repo_id` and `repo_type`.
If you are trying to access a private or gated repo, make sure you are authenticated and your token has the required permissions.
For more details, see https://huggingface.co/docs/huggingface_hub/authentication
Invalid username or password.)
Falling back to 'gpt2' tokenizer as approximation.
Loading text from cache: /home/neo/.cache/llama-benchy/cc6a0b5782734ee3b9069aa3b64cc62c.txt
Total tokens available in text corpus: 159385
Warming up...
Warmup (User only) complete. Delta: 8 tokens (Server: 30, Local: 22)
Warmup (System+Probe) complete. Delta: 13 tokens (Server: 36, Local context: 22, Probe: 1)

Running coherence test...
Coherence test PASSED.
Measuring latency using mode: api...
Average latency (api): 3.01 ms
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



| model              |        test |      t/s (total) |       t/s (req) |      peak t/s |   peak t/s (req) |        ttfr (ms) |     est_ppt (ms) |    e2e_ttft (ms) |
|:-------------------|------------:|-----------------:|----------------:|--------------:|-----------------:|-----------------:|-----------------:|-----------------:|
| qwen3.8-flash-next | pp2048 (c1) |  2100.93 ± 70.71 | 2100.93 ± 70.71 |               |                  |   870.20 ± 36.38 |   867.19 ± 36.38 |   870.20 ± 36.38 |
| qwen3.8-flash-next |   tg32 (c1) |     59.41 ± 2.74 |    59.41 ± 2.74 |  61.33 ± 2.83 |     61.33 ± 2.83 |                  |                  |                  |
| qwen3.8-flash-next | pp2048 (c4) | 2620.72 ± 168.19 |  687.85 ± 64.84 |               |                  | 2730.96 ± 269.71 | 2727.95 ± 269.71 | 2730.96 ± 269.71 |
| qwen3.8-flash-next |   tg32 (c4) |    93.54 ± 28.80 |    33.06 ± 6.91 | 127.83 ± 7.55 |     35.28 ± 5.28 |                  |                  |                  |

llama-benchy (0.4.0)
date: 2026-12-28 20:36:14 | latency mode: api

❯ uvx llama-benchy \
  --base-url http://gx10-d2cf:8000/v1 \
  --model qwen3.8-flash-next \
  --concurrency 1 4
llama-benchy (0.4.0)
Date: 2026-12-28 20:36:39
Benchmarking model: qwen3.8-flash-next at http://gx10-d2cf:8000/v1
Concurrency levels: [1, 4]
Error loading tokenizer 'qwen3.8-flash-next': qwen3.8-flash-next is not a local folder and is not a valid model identifier listed on 'https://huggingface.co/models'
If this is a private repository, make sure to pass a token having permission to this repo either by logging in with `hf auth login` or by passing `token=<your_token>` (lightweight tokenizer error: 401 Client Error. (Request ID: Root=1-6b32ba48-4e42fbef1ddbd008770f9aad;ece8db32-0320-4961-91ba-410a5c9bdf65)

Repository Not Found for url: https://huggingface.co/qwen3.8-flash-next/resolve/main/tokenizer.json.
Please make sure you specified the correct `repo_id` and `repo_type`.
If you are trying to access a private or gated repo, make sure you are authenticated and your token has the required permissions.
For more details, see https://huggingface.co/docs/huggingface_hub/authentication
Invalid username or password.)
Falling back to 'gpt2' tokenizer as approximation.
Loading text from cache: /home/neo/.cache/llama-benchy/cc6a0b5782734ee3b9069aa3b64cc62c.txt
Total tokens available in text corpus: 159385
Warming up...
Warmup (User only) complete. Delta: 8 tokens (Server: 30, Local: 22)
Warmup (System+Probe) complete. Delta: 13 tokens (Server: 36, Local context: 22, Probe: 1)

Running coherence test...
Coherence test PASSED.
Measuring latency using mode: api...
Average latency (api): 2.74 ms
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



| model              |        test |     t/s (total) |       t/s (req) |       peak t/s |   peak t/s (req) |       ttfr (ms) |    est_ppt (ms) |   e2e_ttft (ms) |
|:-------------------|------------:|----------------:|----------------:|---------------:|-----------------:|----------------:|----------------:|----------------:|
| qwen3.8-flash-next | pp2048 (c1) | 2173.48 ± 96.28 | 2173.48 ± 96.28 |                |                  |  887.21 ± 35.28 |  884.46 ± 35.28 |  887.21 ± 35.28 |
| qwen3.8-flash-next |   tg32 (c1) |    59.53 ± 9.75 |    59.53 ± 9.75 |  61.45 ± 10.06 |    61.45 ± 10.06 |                 |                 |                 |
| qwen3.8-flash-next | pp2048 (c4) | 2845.23 ± 32.10 |  712.31 ± 19.47 |                |                  | 2590.79 ± 34.87 | 2588.04 ± 34.87 | 2590.79 ± 34.87 |
| qwen3.8-flash-next |   tg32 (c4) |   131.62 ± 9.97 |    35.68 ± 3.67 | 136.15 ± 10.03 |     36.78 ± 3.86 |                 |                 |                 |

llama-benchy (0.4.0)
date: 2026-12-28 20:36:39 | latency mode: api

❯ uvx llama-benchy \
  --base-url http://gx10-d2cf:8000/v1 \
  --model qwen3.8-flash-next \
  --concurrency 1 4
llama-benchy (0.4.0)
Date: 2026-12-28 20:37:03
Benchmarking model: qwen3.8-flash-next at http://gx10-d2cf:8000/v1
Concurrency levels: [1, 4]
Error loading tokenizer 'qwen3.8-flash-next': qwen3.8-flash-next is not a local folder and is not a valid model identifier listed on 'https://huggingface.co/models'
If this is a private repository, make sure to pass a token having permission to this repo either by logging in with `hf auth login` or by passing `token=<your_token>` (lightweight tokenizer error: 401 Client Error. (Request ID: Root=1-6b32ba86-5ae1bfee027aff60302a56a8;d1086134-6315-406a-99cb-60136cff4b69)

Repository Not Found for url: https://huggingface.co/qwen3.8-flash-next/resolve/main/tokenizer.json.
Please make sure you specified the correct `repo_id` and `repo_type`.
If you are trying to access a private or gated repo, make sure you are authenticated and your token has the required permissions.
For more details, see https://huggingface.co/docs/huggingface_hub/authentication
Invalid username or password.)
Falling back to 'gpt2' tokenizer as approximation.
Loading text from cache: /home/neo/.cache/llama-benchy/cc6a0b5782734ee3b9069aa3b64cc62c.txt
Total tokens available in text corpus: 159385
Warming up...
Warmup (User only) complete. Delta: 8 tokens (Server: 30, Local: 22)
Warmup (System+Probe) complete. Delta: 13 tokens (Server: 36, Local context: 22, Probe: 1)

Running coherence test...
Coherence test PASSED.
Measuring latency using mode: api...
Average latency (api): 2.96 ms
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



| model              |        test |      t/s (total) |       t/s (req) |      peak t/s |   peak t/s (req) |        ttfr (ms) |     est_ppt (ms) |    e2e_ttft (ms) |
|:-------------------|------------:|-----------------:|----------------:|--------------:|-----------------:|-----------------:|-----------------:|-----------------:|
| qwen3.8-flash-next | pp2048 (c1) |  2166.67 ± 67.96 | 2166.67 ± 67.96 |               |                  |    848.90 ± 3.09 |    845.93 ± 3.09 |    848.90 ± 3.09 |
| qwen3.8-flash-next |   tg32 (c1) |    59.26 ± 10.17 |   59.26 ± 10.17 | 61.17 ± 10.50 |    61.17 ± 10.50 |                  |                  |                  |
| qwen3.8-flash-next | pp2048 (c4) | 2651.02 ± 154.42 |  697.12 ± 74.61 |               |                  | 2673.86 ± 249.35 | 2670.90 ± 249.35 | 2673.86 ± 249.35 |
| qwen3.8-flash-next |   tg32 (c4) |    97.39 ± 29.35 |    35.81 ± 7.92 | 130.63 ± 8.68 |     38.31 ± 5.64 |                  |                  |                  |

llama-benchy (0.4.0)
date: 2026-12-28 20:37:03 | latency mode: api

