❯ uvx llama-benchy \
  --base-url http://gx10-d2cf:4000/v1 \
  --model qwen4 \
  --concurrency 1 4
llama-benchy (0.4.0)
Date: 2026-12-20 18:50:08
Benchmarking model: qwen4 at http://gx10-d2cf:4000/v1
Concurrency levels: [1, 4]
Error loading tokenizer 'qwen4': qwen4 is not a local folder and is not a valid model identifier listed on 'https://huggingface.co/models'
If this is a private repository, make sure to pass a token having permission to this repo either by logging in with `hf auth login` or by passing `token=<your_token>` (lightweight tokenizer error: 401 Client Error. (Request ID: Root=1-6b281550-377e823f08ac029c07085081;6e74880c-ccab-4665-a968-4bc344e00b6c)

Repository Not Found for url: https://huggingface.co/qwen4/resolve/main/tokenizer.json.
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
Average latency (api): 3.38 ms
Running test: pp=2048, tg=32, depth=0, concurrency=1
  Warmup (batch size 1)...
  No complete token_ids in response, using stream usage token count
  Run 1/3 (batch size 1)...
  Run 2/3 (batch size 1)...
  Run 3/3 (batch size 1)...
Running test: pp=2048, tg=32, depth=0, concurrency=4
  Warmup (batch size 4)...
  Run 1/3 (batch size 4)...
  Run 2/3 (batch size 4)...
  Run 3/3 (batch size 4)...
Printing results in MD format:



| model   |        test |     t/s (total) |         t/s (req) |      peak t/s |   peak t/s (req) |        ttfr (ms) |     est_ppt (ms) |    e2e_ttft (ms) |
|:--------|------------:|----------------:|------------------:|--------------:|-----------------:|-----------------:|-----------------:|-----------------:|
| qwen4   | pp2048 (c1) | 4403.57 ± 21.18 |   4403.57 ± 21.18 |               |                  |   434.39 ± 12.47 |   431.01 ± 12.47 |   434.39 ± 12.47 |
| qwen4   |   tg32 (c1) |    87.17 ± 5.21 |      87.17 ± 5.21 |  89.98 ± 5.37 |     89.98 ± 5.37 |                  |                  |                  |
| qwen4   | pp2048 (c4) | 4196.51 ± 34.27 | 2226.80 ± 1228.99 |               |                  | 1070.52 ± 491.04 | 1067.14 ± 491.04 | 1070.52 ± 491.04 |
| qwen4   |   tg32 (c4) |    67.91 ± 1.01 |     34.10 ± 16.53 | 102.67 ± 1.25 |    35.16 ± 17.10 |                  |                  |                  |

llama-benchy (0.4.0)
date: 2026-12-20 18:50:08 | latency mode: api

❯ uvx llama-benchy \
  --base-url http://gx10-d2cf:4000/v1 \
  --model qwen4 \
  --concurrency 1 4
llama-benchy (0.4.0)
Date: 2026-12-20 18:50:24
Benchmarking model: qwen4 at http://gx10-d2cf:4000/v1
Concurrency levels: [1, 4]
Error loading tokenizer 'qwen4': qwen4 is not a local folder and is not a valid model identifier listed on 'https://huggingface.co/models'
If this is a private repository, make sure to pass a token having permission to this repo either by logging in with `hf auth login` or by passing `token=<your_token>` (lightweight tokenizer error: 401 Client Error. (Request ID: Root=1-6b281561-6004a062089e40e4716c7e4a;7b329b06-b299-4f4b-9000-df6d55a3a938)

Repository Not Found for url: https://huggingface.co/qwen4/resolve/main/tokenizer.json.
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
Average latency (api): 2.36 ms
Running test: pp=2048, tg=32, depth=0, concurrency=1
  Warmup (batch size 1)...
  No complete token_ids in response, using stream usage token count
  Run 1/3 (batch size 1)...
  Run 2/3 (batch size 1)...
  Run 3/3 (batch size 1)...
Running test: pp=2048, tg=32, depth=0, concurrency=4
  Warmup (batch size 4)...
  Run 1/3 (batch size 4)...
  Run 2/3 (batch size 4)...
  Run 3/3 (batch size 4)...
Printing results in MD format:



| model   |        test |     t/s (total) |         t/s (req) |      peak t/s |   peak t/s (req) |        ttfr (ms) |     est_ppt (ms) |    e2e_ttft (ms) |
|:--------|------------:|----------------:|------------------:|--------------:|-----------------:|-----------------:|-----------------:|-----------------:|
| qwen4   | pp2048 (c1) | 4381.37 ± 36.91 |   4381.37 ± 36.91 |               |                  |    420.39 ± 3.45 |    418.03 ± 3.45 |    420.39 ± 3.45 |
| qwen4   |   tg32 (c1) |    80.77 ± 8.97 |      80.77 ± 8.97 |  83.38 ± 9.26 |     83.38 ± 9.26 |                  |                  |                  |
| qwen4   | pp2048 (c4) | 4238.95 ± 11.23 | 2238.65 ± 1247.78 |               |                  | 1083.98 ± 493.47 | 1081.62 ± 493.47 | 1083.98 ± 493.47 |
| qwen4   |   tg32 (c4) |    68.06 ± 1.40 |     34.48 ± 17.90 | 103.33 ± 1.70 |    35.55 ± 18.52 |                  |                  |                  |

llama-benchy (0.4.0)
date: 2026-12-20 18:50:24 | latency mode: api

❯ uvx llama-benchy \
  --base-url http://gx10-d2cf:4000/v1 \
  --model qwen4 \
  --concurrency 1 4
llama-benchy (0.4.0)
Date: 2026-12-28 10:30:01
Benchmarking model: qwen4 at http://gx10-d2cf:4000/v1
Concurrency levels: [1, 4]
Error loading tokenizer 'qwen4': qwen4 is not a local folder and is not a valid model identifier listed on 'https://huggingface.co/models'
If this is a private repository, make sure to pass a token having permission to this repo either by logging in with `hf auth login` or by passing `token=<your_token>` (lightweight tokenizer error: 401 Client Error. (Request ID: Root=1-6b322c1a-2e0209f972c7ed8676567e10;5814e4ca-f4f0-495c-b5ce-997c4888dfda)

Repository Not Found for url: https://huggingface.co/qwen4/resolve/main/tokenizer.json.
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
Average latency (api): 2.58 ms
Running test: pp=2048, tg=32, depth=0, concurrency=1
  Warmup (batch size 1)...
  No complete token_ids in response, using stream usage token count
  Run 1/3 (batch size 1)...
  Run 2/3 (batch size 1)...
  Run 3/3 (batch size 1)...
Running test: pp=2048, tg=32, depth=0, concurrency=4
  Warmup (batch size 4)...
  Run 1/3 (batch size 4)...
  Run 2/3 (batch size 4)...
  Run 3/3 (batch size 4)...
Printing results in MD format:



| model   |        test |     t/s (total) |         t/s (req) |      peak t/s |   peak t/s (req) |        ttfr (ms) |     est_ppt (ms) |    e2e_ttft (ms) |
|:--------|------------:|----------------:|------------------:|--------------:|-----------------:|-----------------:|-----------------:|-----------------:|
| qwen4   | pp2048 (c1) | 4109.27 ± 51.36 |   4109.27 ± 51.36 |               |                  |    469.38 ± 9.39 |    466.80 ± 9.39 |    469.38 ± 9.39 |
| qwen4   |   tg32 (c1) |    92.02 ± 2.36 |      92.02 ± 2.36 |  94.98 ± 2.43 |     94.98 ± 2.43 |                  |                  |                  |
| qwen4   | pp2048 (c4) | 4107.54 ± 40.24 | 2179.65 ± 1218.05 |               |                  | 1105.70 ± 505.51 | 1103.12 ± 505.51 | 1105.70 ± 505.51 |
| qwen4   |   tg32 (c4) |    65.19 ± 0.84 |     32.11 ± 15.42 | 101.33 ± 1.70 |    32.98 ± 16.04 |                  |                  |                  |

llama-benchy (0.4.0)
date: 2026-12-28 10:30:01 | latency mode: api

❯ uvx llama-benchy \
  --base-url http://gx10-d2cf:4000/v1 \
  --model qwen4 \
  --concurrency 1 4
llama-benchy (0.4.0)
Date: 2026-12-28 10:30:24
Benchmarking model: qwen4 at http://gx10-d2cf:4000/v1
Concurrency levels: [1, 4]
Error loading tokenizer 'qwen4': qwen4 is not a local folder and is not a valid model identifier listed on 'https://huggingface.co/models'
If this is a private repository, make sure to pass a token having permission to this repo either by logging in with `hf auth login` or by passing `token=<your_token>` (lightweight tokenizer error: 401 Client Error. (Request ID: Root=1-6b322c30-177e179d270debd3057e0692;533260f1-5e28-4305-8031-239ad17ea8e0)

Repository Not Found for url: https://huggingface.co/qwen4/resolve/main/tokenizer.json.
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
Average latency (api): 2.79 ms
Running test: pp=2048, tg=32, depth=0, concurrency=1
  Warmup (batch size 1)...
  No complete token_ids in response, using stream usage token count
  Run 1/3 (batch size 1)...
  Run 2/3 (batch size 1)...
  Run 3/3 (batch size 1)...
Running test: pp=2048, tg=32, depth=0, concurrency=4
  Warmup (batch size 4)...
  Run 1/3 (batch size 4)...
  Run 2/3 (batch size 4)...
  Run 3/3 (batch size 4)...
Printing results in MD format:



| model   |        test |     t/s (total) |         t/s (req) |      peak t/s |   peak t/s (req) |        ttfr (ms) |     est_ppt (ms) |    e2e_ttft (ms) |
|:--------|------------:|----------------:|------------------:|--------------:|-----------------:|-----------------:|-----------------:|-----------------:|
| qwen4   | pp2048 (c1) | 4369.31 ± 66.59 |   4369.31 ± 66.59 |               |                  |    438.48 ± 5.02 |    435.69 ± 5.02 |    438.48 ± 5.02 |
| qwen4   |   tg32 (c1) |    86.05 ± 4.98 |      86.05 ± 4.98 |  88.83 ± 5.14 |     88.83 ± 5.14 |                  |                  |                  |
| qwen4   | pp2048 (c4) | 4149.35 ± 20.43 | 2214.38 ± 1263.64 |               |                  | 1103.21 ± 504.36 | 1100.42 ± 504.36 | 1103.21 ± 504.36 |
| qwen4   |   tg32 (c4) |    66.91 ± 1.38 |     34.28 ± 17.53 | 102.33 ± 1.25 |    35.36 ± 18.11 |                  |                  |                  |

llama-benchy (0.4.0)
date: 2026-12-28 10:30:24 | latency mode: api

❯ uvx llama-benchy \
  --base-url http://gx10-d2cf:4000/v1 \
  --model qwen4 \
  --concurrency 1 4
llama-benchy (0.4.0)
Date: 2026-12-28 10:30:40
Benchmarking model: qwen4 at http://gx10-d2cf:4000/v1
Concurrency levels: [1, 4]
Error loading tokenizer 'qwen4': qwen4 is not a local folder and is not a valid model identifier listed on 'https://huggingface.co/models'
If this is a private repository, make sure to pass a token having permission to this repo either by logging in with `hf auth login` or by passing `token=<your_token>` (lightweight tokenizer error: 401 Client Error. (Request ID: Root=1-6b322c40-1140f3727db9f5c07bfade2f;c99a6cd2-9d1f-4e2c-b542-5f8d10188a65)

Repository Not Found for url: https://huggingface.co/qwen4/resolve/main/tokenizer.json.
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
Average latency (api): 3.52 ms
Running test: pp=2048, tg=32, depth=0, concurrency=1
  Warmup (batch size 1)...
  No complete token_ids in response, using stream usage token count
  Run 1/3 (batch size 1)...
  Run 2/3 (batch size 1)...
  Run 3/3 (batch size 1)...
Running test: pp=2048, tg=32, depth=0, concurrency=4
  Warmup (batch size 4)...
  Run 1/3 (batch size 4)...
  Run 2/3 (batch size 4)...
  Run 3/3 (batch size 4)...
Printing results in MD format:



| model   |        test |     t/s (total) |         t/s (req) |      peak t/s |   peak t/s (req) |        ttfr (ms) |     est_ppt (ms) |    e2e_ttft (ms) |
|:--------|------------:|----------------:|------------------:|--------------:|-----------------:|-----------------:|-----------------:|-----------------:|
| qwen4   | pp2048 (c1) | 4179.37 ± 37.95 |   4179.37 ± 37.95 |               |                  |   448.90 ± 22.70 |   445.38 ± 22.70 |   448.90 ± 22.70 |
| qwen4   |   tg32 (c1) |    95.15 ± 6.42 |      95.15 ± 6.42 |  98.22 ± 6.62 |     98.22 ± 6.62 |                  |                  |                  |
| qwen4   | pp2048 (c4) | 4208.00 ± 54.62 | 2232.95 ± 1267.58 |               |                  | 1104.97 ± 501.13 | 1101.45 ± 501.13 | 1104.97 ± 501.13 |
| qwen4   |   tg32 (c4) |    66.44 ± 1.41 |     34.22 ± 17.92 | 102.00 ± 0.82 |    35.18 ± 18.58 |                  |                  |                  |

llama-benchy (0.4.0)
date: 2026-12-28 10:30:40 | latency mode: api

❯ uvx llama-benchy \
  --base-url http://gx10-d2cf:4000/v1 \
  --model qwen4 \
  --concurrency 1 4
llama-benchy (0.4.0)
Date: 2026-12-28 10:30:56
Benchmarking model: qwen4 at http://gx10-d2cf:4000/v1
Concurrency levels: [1, 4]
Error loading tokenizer 'qwen4': qwen4 is not a local folder and is not a valid model identifier listed on 'https://huggingface.co/models'
If this is a private repository, make sure to pass a token having permission to this repo either by logging in with `hf auth login` or by passing `token=<your_token>` (lightweight tokenizer error: 401 Client Error. (Request ID: Root=1-6b322c50-67abf60c3b55d87e1fc7f5d4;ea159a90-8b1b-447d-8769-fb21a1dd8a05)

Repository Not Found for url: https://huggingface.co/qwen4/resolve/main/tokenizer.json.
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
Average latency (api): 2.63 ms
Running test: pp=2048, tg=32, depth=0, concurrency=1
  Warmup (batch size 1)...
  No complete token_ids in response, using stream usage token count
  Run 1/3 (batch size 1)...
  Run 2/3 (batch size 1)...
  Run 3/3 (batch size 1)...
Running test: pp=2048, tg=32, depth=0, concurrency=4
  Warmup (batch size 4)...
  Run 1/3 (batch size 4)...
  Run 2/3 (batch size 4)...
  Run 3/3 (batch size 4)...
Printing results in MD format:



| model   |        test |      t/s (total) |         t/s (req) |      peak t/s |   peak t/s (req) |        ttfr (ms) |     est_ppt (ms) |    e2e_ttft (ms) |
|:--------|------------:|-----------------:|------------------:|--------------:|-----------------:|-----------------:|-----------------:|-----------------:|
| qwen4   | pp2048 (c1) | 4223.55 ± 123.54 |  4223.55 ± 123.54 |               |                  |   440.80 ± 16.39 |   438.17 ± 16.39 |   440.80 ± 16.39 |
| qwen4   |   tg32 (c1) |     91.59 ± 1.48 |      91.59 ± 1.48 |  94.54 ± 1.53 |     94.54 ± 1.53 |                  |                  |                  |
| qwen4   | pp2048 (c4) |   4202.57 ± 9.04 | 2221.25 ± 1251.96 |               |                  | 1096.48 ± 497.23 | 1093.85 ± 497.23 | 1096.48 ± 497.23 |
| qwen4   |   tg32 (c4) |     67.25 ± 0.28 |     34.26 ± 17.02 | 102.67 ± 0.47 |    35.35 ± 17.57 |                  |                  |                  |

llama-benchy (0.4.0)
date: 2026-12-28 10:30:56 | latency mode: api

