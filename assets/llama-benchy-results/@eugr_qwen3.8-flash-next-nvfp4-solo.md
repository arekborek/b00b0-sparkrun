❯ uvx llama-benchy \
  --base-url http://gx10-d2cf:4000/v1 \
  --model qwen3.8-flash-next \
  --concurrency 1 4
llama-benchy (0.4.0)
Date: 2026-12-06 14:49:38
Benchmarking model: qwen3.8-flash-next at http://gx10-d2cf:4000/v1
Concurrency levels: [1, 4]
[transformers] PyTorch was not found. Models won't be available and only tokenizers, configuration and file/data utilities can be used.
Error loading tokenizer 'qwen3.8-flash-next': qwen3.8-flash-next is not a local folder and is not a valid model identifier listed on 'https://huggingface.co/models'
If this is a private repository, make sure to pass a token having permission to this repo either by logging in with `hf auth login` or by passing `token=<your_token>` (lightweight tokenizer error: 401 Client Error. (Request ID: Root=1-6b1567f3-5197cc4700f80c81645c1da0;3a197522-8781-453f-bb38-aca6fce46b60)

Repository Not Found for url: https://huggingface.co/qwen3.8-flash-next/resolve/main/tokenizer.json.
Please make sure you specified the correct `repo_id` and `repo_type`.
If you are trying to access a private or gated repo, make sure you are authenticated and your token has the required permissions.
For more details, see https://huggingface.co/docs/huggingface_hub/authentication
Invalid username or password.)
Falling back to 'gpt2' tokenizer as approximation.
Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
Loading text from cache: /Users/arek/.cache/llama-benchy/cc6a0b5782734ee3b9069aa3b64cc62c.txt
Total tokens available in text corpus: 159385
Warming up...
Warmup (User only) complete. Delta: 50 tokens (Server: 72, Local: 22)
Warmup (System+Probe) complete. Delta: 51 tokens (Server: 74, Local context: 22, Probe: 1)

Running coherence test...
Coherence test PASSED.
Measuring latency using mode: api...
Average latency (api): 4.62 ms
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



| model              |        test |    t/s (total) |      t/s (req) |      peak t/s |   peak t/s (req) |        ttfr (ms) |     est_ppt (ms) |    e2e_ttft (ms) |
|:-------------------|------------:|---------------:|---------------:|--------------:|-----------------:|-----------------:|-----------------:|-----------------:|
| qwen3.8-flash-next | pp2048 (c1) | 1710.09 ± 9.92 | 1710.09 ± 9.92 |               |                  |  1106.98 ± 21.83 |  1102.36 ± 21.83 |  1106.98 ± 21.83 |
| qwen3.8-flash-next |   tg32 (c1) |   44.40 ± 3.21 |   44.40 ± 3.21 |  45.83 ± 3.31 |     45.83 ± 3.31 |                  |                  |                  |
| qwen3.8-flash-next | pp2048 (c4) | 1898.74 ± 4.52 | 522.39 ± 70.87 |               |                  | 3633.37 ± 404.90 | 3628.75 ± 404.90 | 3633.37 ± 404.90 |
| qwen3.8-flash-next |   tg32 (c4) |   51.52 ± 1.94 |   20.65 ± 4.43 | 100.33 ± 3.09 |     25.25 ± 2.92 |                  |                  |                  |

llama-benchy (0.4.0)
date: 2026-12-06 14:49:38 | latency mode: api

~ took 33s 
❯ uvx llama-benchy \
  --base-url http://gx10-d2cf:4000/v1 \
  --model qwen3.8-flash-next \
  --concurrency 1 4
llama-benchy (0.4.0)
Date: 2026-12-06 14:50:23
Benchmarking model: qwen3.8-flash-next at http://gx10-d2cf:4000/v1
Concurrency levels: [1, 4]
[transformers] PyTorch was not found. Models won't be available and only tokenizers, configuration and file/data utilities can be used.
Error loading tokenizer 'qwen3.8-flash-next': qwen3.8-flash-next is not a local folder and is not a valid model identifier listed on 'https://huggingface.co/models'
If this is a private repository, make sure to pass a token having permission to this repo either by logging in with `hf auth login` or by passing `token=<your_token>` (lightweight tokenizer error: 401 Client Error. (Request ID: Root=1-6b15681f-3d8001b8654fcec07b70d053;b997946d-d1b9-403f-baf2-c1579f04fd57)

Repository Not Found for url: https://huggingface.co/qwen3.8-flash-next/resolve/main/tokenizer.json.
Please make sure you specified the correct `repo_id` and `repo_type`.
If you are trying to access a private or gated repo, make sure you are authenticated and your token has the required permissions.
For more details, see https://huggingface.co/docs/huggingface_hub/authentication
Invalid username or password.)
Falling back to 'gpt2' tokenizer as approximation.
Loading text from cache: /Users/arek/.cache/llama-benchy/cc6a0b5782734ee3b9069aa3b64cc62c.txt
Total tokens available in text corpus: 159385
Warming up...
Warmup (User only) complete. Delta: 50 tokens (Server: 72, Local: 22)
Warmup (System+Probe) complete. Delta: 51 tokens (Server: 74, Local context: 22, Probe: 1)

Running coherence test...
Coherence test PASSED.
Measuring latency using mode: api...
Average latency (api): 5.43 ms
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



| model              |        test |     t/s (total) |       t/s (req) |      peak t/s |   peak t/s (req) |        ttfr (ms) |     est_ppt (ms) |    e2e_ttft (ms) |
|:-------------------|------------:|----------------:|----------------:|--------------:|-----------------:|-----------------:|-----------------:|-----------------:|
| qwen3.8-flash-next | pp2048 (c1) | 1712.71 ± 22.91 | 1712.71 ± 22.91 |               |                  |  1093.70 ± 33.61 |  1088.27 ± 33.61 |  1093.70 ± 33.61 |
| qwen3.8-flash-next |   tg32 (c1) |    38.64 ± 2.77 |    38.64 ± 2.77 |  39.89 ± 2.86 |     39.89 ± 2.86 |                  |                  |                  |
| qwen3.8-flash-next | pp2048 (c4) |  1893.84 ± 2.18 |  520.17 ± 72.92 |               |                  | 3640.20 ± 401.79 | 3634.77 ± 401.79 | 3640.20 ± 401.79 |
| qwen3.8-flash-next |   tg32 (c4) |    55.40 ± 3.25 |    23.00 ± 5.08 | 105.67 ± 5.79 |     27.18 ± 2.79 |                  |                  |                  |

llama-benchy (0.4.0)
date: 2026-12-06 14:50:23 | latency mode: api

~ took 31s 
❯ 
