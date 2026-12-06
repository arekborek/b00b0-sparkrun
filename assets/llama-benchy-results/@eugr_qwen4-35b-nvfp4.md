❯ uvx llama-benchy \
  --base-url http://gx10-d2cf:4000/v1 \
  --model qwen4-35b \         
  --concurrency 1 4
llama-benchy (0.4.0)
Date: 2026-12-06 15:11:07
Benchmarking model: qwen4-35b at http://gx10-d2cf:4000/v1
Concurrency levels: [1, 4]
[transformers] PyTorch was not found. Models won't be available and only tokenizers, configuration and file/data utilities can be used.
Error loading tokenizer 'qwen4-35b': qwen4-35b is not a local folder and is not a valid model identifier listed on 'https://huggingface.co/models'
If this is a private repository, make sure to pass a token having permission to this repo either by logging in with `hf auth login` or by passing `token=<your_token>` (lightweight tokenizer error: 401 Client Error. (Request ID: Root=1-6b156cfb-263687030aab97e37cb910f5;05657ca0-7015-4d6a-9ddc-c12f6f4a3558)

Repository Not Found for url: https://huggingface.co/qwen4-35b/resolve/main/tokenizer.json.
Please make sure you specified the correct `repo_id` and `repo_type`.
If you are trying to access a private or gated repo, make sure you are authenticated and your token has the required permissions.
For more details, see https://huggingface.co/docs/huggingface_hub/authentication
Invalid username or password.)
Falling back to 'gpt2' tokenizer as approximation.
Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
Loading text from cache: /Users/arek/.cache/llama-benchy/cc6a0b5782734ee3b9069aa3b64cc62c.txt
Total tokens available in text corpus: 159385
Warming up...
Warmup (User only) complete. Delta: 21 tokens (Server: 43, Local: 22)
Warmup (System+Probe) complete. Delta: 26 tokens (Server: 49, Local context: 22, Probe: 1)

Running coherence test...
Coherence test PASSED.
Measuring latency using mode: api...
Average latency (api): 4.91 ms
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



| model     |        test |      t/s (total) |        t/s (req) |      peak t/s |   peak t/s (req) |        ttfr (ms) |     est_ppt (ms) |    e2e_ttft (ms) |
|:----------|------------:|-----------------:|-----------------:|--------------:|-----------------:|-----------------:|-----------------:|-----------------:|
| qwen4-35b | pp2048 (c1) | 5922.49 ± 139.88 | 5922.49 ± 139.88 |               |                  |    323.01 ± 4.50 |    318.10 ± 4.50 |    323.01 ± 4.50 |
| qwen4-35b |   tg32 (c1) |     51.01 ± 6.95 |     51.01 ± 6.95 |  52.66 ± 7.18 |     52.66 ± 7.18 |                  |                  |                  |
| qwen4-35b | pp2048 (c4) |  5867.68 ± 84.97 | 1802.05 ± 481.25 |               |                  | 1102.20 ± 214.95 | 1097.29 ± 214.95 | 1102.20 ± 214.95 |
| qwen4-35b |   tg32 (c4) |    94.83 ± 13.04 |     35.31 ± 6.37 | 125.33 ± 0.47 |     37.94 ± 5.06 |                  |                  |                  |

llama-benchy (0.4.0)
date: 2026-12-06 15:11:07 | latency mode: api

~ took 16s 
❯ uvx llama-benchy \
  --base-url http://gx10-d2cf:4000/v1 \
  --model qwen4-35b \
  --concurrency 1 4
llama-benchy (0.4.0)
Date: 2026-12-06 15:11:29
Benchmarking model: qwen4-35b at http://gx10-d2cf:4000/v1
Concurrency levels: [1, 4]
[transformers] PyTorch was not found. Models won't be available and only tokenizers, configuration and file/data utilities can be used.
Error loading tokenizer 'qwen4-35b': qwen4-35b is not a local folder and is not a valid model identifier listed on 'https://huggingface.co/models'
If this is a private repository, make sure to pass a token having permission to this repo either by logging in with `hf auth login` or by passing `token=<your_token>` (lightweight tokenizer error: 401 Client Error. (Request ID: Root=1-6b156d11-09b18093157856611405b516;0ab1bdfa-d7a8-4a52-8ce8-742a5f2bcd35)

Repository Not Found for url: https://huggingface.co/qwen4-35b/resolve/main/tokenizer.json.
Please make sure you specified the correct `repo_id` and `repo_type`.
If you are trying to access a private or gated repo, make sure you are authenticated and your token has the required permissions.
For more details, see https://huggingface.co/docs/huggingface_hub/authentication
Invalid username or password.)
Falling back to 'gpt2' tokenizer as approximation.
Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
Loading text from cache: /Users/arek/.cache/llama-benchy/cc6a0b5782734ee3b9069aa3b64cc62c.txt
Total tokens available in text corpus: 159385
Warming up...
Warmup (User only) complete. Delta: 21 tokens (Server: 43, Local: 22)
Warmup (System+Probe) complete. Delta: 26 tokens (Server: 49, Local context: 22, Probe: 1)

Running coherence test...
Coherence test PASSED.
Measuring latency using mode: api...
Average latency (api): 4.96 ms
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



| model     |        test |      t/s (total) |        t/s (req) |      peak t/s |   peak t/s (req) |        ttfr (ms) |     est_ppt (ms) |    e2e_ttft (ms) |
|:----------|------------:|-----------------:|-----------------:|--------------:|-----------------:|-----------------:|-----------------:|-----------------:|
| qwen4-35b | pp2048 (c1) |  5527.67 ± 98.71 |  5527.67 ± 98.71 |               |                  |    353.76 ± 6.97 |    348.79 ± 6.97 |    353.76 ± 6.97 |
| qwen4-35b |   tg32 (c1) |     53.42 ± 2.89 |     53.42 ± 2.89 |  55.14 ± 2.99 |     55.14 ± 2.99 |                  |                  |                  |
| qwen4-35b | pp2048 (c4) | 5743.93 ± 167.86 | 1779.68 ± 481.50 |               |                  | 1097.92 ± 213.47 | 1092.96 ± 213.47 | 1097.92 ± 213.47 |
| qwen4-35b |   tg32 (c4) |   100.23 ± 12.15 |     36.10 ± 6.68 | 126.00 ± 0.00 |     37.92 ± 6.01 |                  |                  |                  |

llama-benchy (0.4.0)
date: 2026-12-06 15:11:29 | latency mode: api

~ took 14s 
❯ 
