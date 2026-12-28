❯ uvx llama-benchy \
  --base-url http://gx10-d2cf:8888/v1 \
  --model qwen4-35b-a3b-dflash2 \
  --concurrency 1 4
llama-benchy (0.4.0)
Date: 2026-12-28 16:03:22
Benchmarking model: qwen4-35b-a3b-dflash2 at http://gx10-d2cf:8888/v1
Concurrency levels: [1, 4]
Error loading tokenizer 'qwen4-35b-a3b-dflash2': qwen4-35b-a3b-dflash2 is not a local folder and is not a valid model identifier listed on 'https://huggingface.co/models'
If this is a private repository, make sure to pass a token having permission to this repo either by logging in with `hf auth login` or by passing `token=<your_token>` (lightweight tokenizer error: 401 Client Error. (Request ID: Root=1-6b327a3b-5abfb136580535e872c572ba;246b73af-987e-49d8-8d28-50320d824dbc)

Repository Not Found for url: https://huggingface.co/qwen4-35b-a3b-dflash2/resolve/main/tokenizer.json.
Please make sure you specified the correct `repo_id` and `repo_type`.
If you are trying to access a private or gated repo, make sure you are authenticated and your token has the required permissions.
For more details, see https://huggingface.co/docs/huggingface_hub/authentication
Invalid username or password.)
Falling back to 'gpt2' tokenizer as approximation.
Loading text from cache: /home/neo/.cache/llama-benchy/cc6a0b5782734ee3b9069aa3b64cc62c.txt
Total tokens available in text corpus: 159385
Warming up...
Warmup (User only) complete. Delta: 21 tokens (Server: 43, Local: 22)
Warmup (System+Probe) complete. Delta: 26 tokens (Server: 49, Local context: 22, Probe: 1)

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



| model                 |        test |     t/s (total) |       t/s (req) |      peak t/s |   peak t/s (req) |       ttfr (ms) |    est_ppt (ms) |   e2e_ttft (ms) |
|:----------------------|------------:|----------------:|----------------:|--------------:|-----------------:|----------------:|----------------:|----------------:|
| qwen4-35b-a3b-dflash2 | pp2048 (c1) | 5042.57 ± 36.04 | 5042.57 ± 36.04 |               |                  |  369.79 ± 14.32 |  367.10 ± 14.32 |  369.79 ± 14.32 |
| qwen4-35b-a3b-dflash2 |   tg32 (c1) |    80.55 ± 4.16 |    80.55 ± 4.16 |  83.15 ± 4.29 |     83.15 ± 4.29 |                 |                 |                 |
| qwen4-35b-a3b-dflash2 | pp2048 (c4) | 5915.79 ± 18.92 | 1482.58 ± 61.89 |               |                  | 1225.50 ± 15.17 | 1222.81 ± 15.17 | 1225.50 ± 15.17 |
| qwen4-35b-a3b-dflash2 |   tg32 (c4) |   164.82 ± 9.58 |    46.23 ± 5.17 | 170.14 ± 9.89 |     47.72 ± 5.34 |                 |                 |                 |

llama-benchy (0.4.0)
date: 2026-12-28 16:03:22 | latency mode: api

❯ uvx llama-benchy \
  --base-url http://gx10-d2cf:8888/v1 \
  --model qwen4-35b-a3b-dflash2 \
  --concurrency 1 4
llama-benchy (0.4.0)
Date: 2026-12-28 16:03:38
Benchmarking model: qwen4-35b-a3b-dflash2 at http://gx10-d2cf:8888/v1
Concurrency levels: [1, 4]
Error loading tokenizer 'qwen4-35b-a3b-dflash2': qwen4-35b-a3b-dflash2 is not a local folder and is not a valid model identifier listed on 'https://huggingface.co/models'
If this is a private repository, make sure to pass a token having permission to this repo either by logging in with `hf auth login` or by passing `token=<your_token>` (lightweight tokenizer error: 401 Client Error. (Request ID: Root=1-6b327a4a-681e9f4b678edf283af64442;3f2a91c1-f208-41d9-b2c6-5acc4beb51f0)

Repository Not Found for url: https://huggingface.co/qwen4-35b-a3b-dflash2/resolve/main/tokenizer.json.
Please make sure you specified the correct `repo_id` and `repo_type`.
If you are trying to access a private or gated repo, make sure you are authenticated and your token has the required permissions.
For more details, see https://huggingface.co/docs/huggingface_hub/authentication
Invalid username or password.)
Falling back to 'gpt2' tokenizer as approximation.
Loading text from cache: /home/neo/.cache/llama-benchy/cc6a0b5782734ee3b9069aa3b64cc62c.txt
Total tokens available in text corpus: 159385
Warming up...
Warmup (User only) complete. Delta: 21 tokens (Server: 43, Local: 22)
Warmup (System+Probe) complete. Delta: 26 tokens (Server: 49, Local context: 22, Probe: 1)

Running coherence test...
Coherence test PASSED.
Measuring latency using mode: api...
Average latency (api): 2.84 ms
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



| model                 |        test |     t/s (total) |       t/s (req) |       peak t/s |   peak t/s (req) |      ttfr (ms) |   est_ppt (ms) |   e2e_ttft (ms) |
|:----------------------|------------:|----------------:|----------------:|---------------:|-----------------:|---------------:|---------------:|----------------:|
| qwen4-35b-a3b-dflash2 | pp2048 (c1) | 4992.73 ± 26.86 | 4992.73 ± 26.86 |                |                  |  361.35 ± 5.08 |  358.51 ± 5.08 |   361.35 ± 5.08 |
| qwen4-35b-a3b-dflash2 |   tg32 (c1) |    77.75 ± 3.57 |    77.75 ± 3.57 |   80.25 ± 3.68 |     80.25 ± 3.68 |                |                |                 |
| qwen4-35b-a3b-dflash2 | pp2048 (c4) |  5896.32 ± 4.23 | 1477.78 ± 34.57 |                |                  | 1257.37 ± 4.49 | 1254.53 ± 4.49 |  1257.37 ± 4.49 |
| qwen4-35b-a3b-dflash2 |   tg32 (c4) |  177.83 ± 13.79 |    48.80 ± 5.36 | 183.57 ± 14.23 |     50.38 ± 5.53 |                |                |                 |

llama-benchy (0.4.0)
date: 2026-12-28 16:03:38 | latency mode: api

❯ uvx llama-benchy \
  --base-url http://gx10-d2cf:8888/v1 \
  --model qwen4-35b-a3b-dflash2 \
  --concurrency 1 4
llama-benchy (0.4.0)
Date: 2026-12-28 16:03:52
Benchmarking model: qwen4-35b-a3b-dflash2 at http://gx10-d2cf:8888/v1
Concurrency levels: [1, 4]
Error loading tokenizer 'qwen4-35b-a3b-dflash2': qwen4-35b-a3b-dflash2 is not a local folder and is not a valid model identifier listed on 'https://huggingface.co/models'
If this is a private repository, make sure to pass a token having permission to this repo either by logging in with `hf auth login` or by passing `token=<your_token>` (lightweight tokenizer error: 401 Client Error. (Request ID: Root=1-6b327a58-7c45731d7d751dd41163ecdd;8e8e1fb6-7b57-4f44-94d0-24b447fc6c5e)

Repository Not Found for url: https://huggingface.co/qwen4-35b-a3b-dflash2/resolve/main/tokenizer.json.
Please make sure you specified the correct `repo_id` and `repo_type`.
If you are trying to access a private or gated repo, make sure you are authenticated and your token has the required permissions.
For more details, see https://huggingface.co/docs/huggingface_hub/authentication
Invalid username or password.)
Falling back to 'gpt2' tokenizer as approximation.
Loading text from cache: /home/neo/.cache/llama-benchy/cc6a0b5782734ee3b9069aa3b64cc62c.txt
Total tokens available in text corpus: 159385
Warming up...
Warmup (User only) complete. Delta: 21 tokens (Server: 43, Local: 22)
Warmup (System+Probe) complete. Delta: 26 tokens (Server: 49, Local context: 22, Probe: 1)

Running coherence test...
Coherence test PASSED.
Measuring latency using mode: api...
Average latency (api): 2.91 ms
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



| model                 |        test |     t/s (total) |       t/s (req) |      peak t/s |   peak t/s (req) |       ttfr (ms) |    est_ppt (ms) |   e2e_ttft (ms) |
|:----------------------|------------:|----------------:|----------------:|--------------:|-----------------:|----------------:|----------------:|----------------:|
| qwen4-35b-a3b-dflash2 | pp2048 (c1) | 5032.29 ± 18.64 | 5032.29 ± 18.64 |               |                  |   374.30 ± 3.08 |   371.39 ± 3.08 |   374.30 ± 3.08 |
| qwen4-35b-a3b-dflash2 |   tg32 (c1) |    80.06 ± 4.10 |    80.06 ± 4.10 |  82.64 ± 4.23 |     82.64 ± 4.23 |                 |                 |                 |
| qwen4-35b-a3b-dflash2 | pp2048 (c4) | 5912.58 ± 14.54 | 1481.94 ± 28.01 |               |                  | 1258.33 ± 11.96 | 1255.42 ± 11.96 | 1258.33 ± 11.96 |
| qwen4-35b-a3b-dflash2 |   tg32 (c4) |   165.83 ± 3.33 |    45.36 ± 3.97 | 171.18 ± 3.44 |     46.82 ± 4.10 |                 |                 |                 |

llama-benchy (0.4.0)
date: 2026-12-28 16:03:52 | latency mode: api

❯ uvx llama-benchy \
  --base-url http://gx10-d2cf:8888/v1 \
  --model qwen4-35b-a3b-dflash2 \
  --concurrency 1 4
llama-benchy (0.4.0)
Date: 2026-12-28 16:04:07
Benchmarking model: qwen4-35b-a3b-dflash2 at http://gx10-d2cf:8888/v1
Concurrency levels: [1, 4]
Error loading tokenizer 'qwen4-35b-a3b-dflash2': qwen4-35b-a3b-dflash2 is not a local folder and is not a valid model identifier listed on 'https://huggingface.co/models'
If this is a private repository, make sure to pass a token having permission to this repo either by logging in with `hf auth login` or by passing `token=<your_token>` (lightweight tokenizer error: 401 Client Error. (Request ID: Root=1-6b327a67-7a89d7e27e78b85d0fd52a08;6ddba894-b580-457d-b67a-ab1ffd82db02)

Repository Not Found for url: https://huggingface.co/qwen4-35b-a3b-dflash2/resolve/main/tokenizer.json.
Please make sure you specified the correct `repo_id` and `repo_type`.
If you are trying to access a private or gated repo, make sure you are authenticated and your token has the required permissions.
For more details, see https://huggingface.co/docs/huggingface_hub/authentication
Invalid username or password.)
Falling back to 'gpt2' tokenizer as approximation.
Loading text from cache: /home/neo/.cache/llama-benchy/cc6a0b5782734ee3b9069aa3b64cc62c.txt
Total tokens available in text corpus: 159385
Warming up...
Warmup (User only) complete. Delta: 21 tokens (Server: 43, Local: 22)
Warmup (System+Probe) complete. Delta: 26 tokens (Server: 49, Local context: 22, Probe: 1)

Running coherence test...
Coherence test PASSED.
Measuring latency using mode: api...
Average latency (api): 2.93 ms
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



| model                 |        test |     t/s (total) |       t/s (req) |      peak t/s |   peak t/s (req) |       ttfr (ms) |    est_ppt (ms) |   e2e_ttft (ms) |
|:----------------------|------------:|----------------:|----------------:|--------------:|-----------------:|----------------:|----------------:|----------------:|
| qwen4-35b-a3b-dflash2 | pp2048 (c1) | 5048.48 ± 13.38 | 5048.48 ± 13.38 |               |                  |   379.40 ± 5.24 |   376.47 ± 5.24 |   379.40 ± 5.24 |
| qwen4-35b-a3b-dflash2 |   tg32 (c1) |    96.46 ± 6.19 |    96.46 ± 6.19 |  99.57 ± 6.39 |     99.57 ± 6.39 |                 |                 |                 |
| qwen4-35b-a3b-dflash2 | pp2048 (c4) | 5914.95 ± 12.56 | 1482.54 ± 19.83 |               |                  | 1261.15 ± 14.61 | 1258.22 ± 14.61 | 1261.15 ± 14.61 |
| qwen4-35b-a3b-dflash2 |   tg32 (c4) |   159.30 ± 7.93 |    43.79 ± 3.55 | 164.43 ± 8.19 |     45.20 ± 3.66 |                 |                 |                 |

llama-benchy (0.4.0)
date: 2026-12-28 16:04:07 | latency mode: api

