❯ uvx llama-benchy \
  --base-url http://gx10-d2cf:8000/v1 \
  --model muse-glimmer-1.5 \
  --concurrency 1 4
llama-benchy (0.4.0)
Date: 2026-12-28 14:26:21
Benchmarking model: muse-glimmer-1.5 at http://gx10-d2cf:8000/v1
Concurrency levels: [1, 4]
Error loading tokenizer 'muse-glimmer-1.5': muse-glimmer-1.5 is not a local folder and is not a valid model identifier listed on 'https://huggingface.co/models'
If this is a private repository, make sure to pass a token having permission to this repo either by logging in with `hf auth login` or by passing `token=<your_token>` (lightweight tokenizer error: 401 Client Error. (Request ID: Root=1-6b32637d-5f9bb9bd0d04e5981aed5488;f18f1801-0bbb-4209-8f06-05625f30877f)

Repository Not Found for url: https://huggingface.co/muse-glimmer-1.5/resolve/main/tokenizer.json.
Please make sure you specified the correct `repo_id` and `repo_type`.
If you are trying to access a private or gated repo, make sure you are authenticated and your token has the required permissions.
For more details, see https://huggingface.co/docs/huggingface_hub/authentication
Invalid username or password.)
Falling back to 'gpt2' tokenizer as approximation.
Loading text from cache: /home/neo/.cache/llama-benchy/cc6a0b5782734ee3b9069aa3b64cc62c.txt
Total tokens available in text corpus: 159385
Warming up...
Warmup (User only) complete. Delta: 151 tokens (Server: 173, Local: 22)
Warmup (System+Probe) complete. Delta: 151 tokens (Server: 174, Local context: 22, Probe: 1)

Running coherence test...
Coherence test PASSED.
Measuring latency using mode: api...
Average latency (api): 2.76 ms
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



| model            |        test |      t/s (total) |        t/s (req) |        peak t/s |   peak t/s (req) |        ttfr (ms) |     est_ppt (ms) |    e2e_ttft (ms) |
|:-----------------|------------:|-----------------:|-----------------:|----------------:|-----------------:|-----------------:|-----------------:|-----------------:|
| muse-glimmer-1.5 | pp2048 (c1) | 3267.07 ± 223.40 | 3267.07 ± 223.40 |                 |                  |   574.63 ± 51.32 |   571.87 ± 51.32 |   672.34 ± 52.16 |
| muse-glimmer-1.5 |   tg32 (c1) |    81.70 ± 76.87 |    81.70 ± 76.87 | 152.54 ± 170.39 |  152.54 ± 170.39 |                  |                  |                  |
| muse-glimmer-1.5 | pp2048 (c4) |  3091.05 ± 11.46 | 1518.39 ± 780.96 |                 |                  | 1513.71 ± 615.76 | 1510.95 ± 615.76 | 1945.58 ± 440.65 |
| muse-glimmer-1.5 |   tg32 (c4) |     57.44 ± 7.00 |    49.10 ± 32.42 |   107.00 ± 3.56 |    66.88 ± 38.39 |                  |                  |                  |

llama-benchy (0.4.0)
date: 2026-12-28 14:26:21 | latency mode: api

❯ uvx llama-benchy \
  --base-url http://gx10-d2cf:8000/v1 \
  --model muse-glimmer-1.5 \
  --concurrency 1 4
llama-benchy (0.4.0)
Date: 2026-12-28 14:26:44
Benchmarking model: muse-glimmer-1.5 at http://gx10-d2cf:8000/v1
Concurrency levels: [1, 4]
Error loading tokenizer 'muse-glimmer-1.5': muse-glimmer-1.5 is not a local folder and is not a valid model identifier listed on 'https://huggingface.co/models'
If this is a private repository, make sure to pass a token having permission to this repo either by logging in with `hf auth login` or by passing `token=<your_token>` (lightweight tokenizer error: 401 Client Error. (Request ID: Root=1-6b326394-79f0d7602bf213a13c22d6f0;a124fc3b-e7d8-488e-8386-21839b798d62)

Repository Not Found for url: https://huggingface.co/muse-glimmer-1.5/resolve/main/tokenizer.json.
Please make sure you specified the correct `repo_id` and `repo_type`.
If you are trying to access a private or gated repo, make sure you are authenticated and your token has the required permissions.
For more details, see https://huggingface.co/docs/huggingface_hub/authentication
Invalid username or password.)
Falling back to 'gpt2' tokenizer as approximation.
Loading text from cache: /home/neo/.cache/llama-benchy/cc6a0b5782734ee3b9069aa3b64cc62c.txt
Total tokens available in text corpus: 159385
Warming up...
Warmup (User only) complete. Delta: 151 tokens (Server: 173, Local: 22)
Warmup (System+Probe) complete. Delta: 151 tokens (Server: 174, Local context: 22, Probe: 1)

Running coherence test...
Coherence test PASSED.
Measuring latency using mode: api...
Average latency (api): 2.36 ms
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



| model            |        test |     t/s (total) |        t/s (req) |        peak t/s |   peak t/s (req) |        ttfr (ms) |     est_ppt (ms) |    e2e_ttft (ms) |
|:-----------------|------------:|----------------:|-----------------:|----------------:|-----------------:|-----------------:|-----------------:|-----------------:|
| muse-glimmer-1.5 | pp2048 (c1) | 3021.26 ± 16.24 |  3021.26 ± 16.24 |                 |                  |   597.67 ± 16.80 |   595.31 ± 16.80 |   695.63 ± 17.41 |
| muse-glimmer-1.5 |   tg32 (c1) |  108.62 ± 66.81 |   108.62 ± 66.81 | 215.77 ± 138.79 |  215.77 ± 138.79 |                  |                  |                  |
| muse-glimmer-1.5 | pp2048 (c4) |  3089.30 ± 9.21 | 1536.78 ± 833.87 |                 |                  | 1515.77 ± 619.11 | 1513.40 ± 619.11 | 1950.11 ± 444.83 |
| muse-glimmer-1.5 |   tg32 (c4) |    56.46 ± 4.02 |    50.17 ± 29.98 |   107.67 ± 4.50 |    62.96 ± 38.99 |                  |                  |                  |

llama-benchy (0.4.0)
date: 2026-12-28 14:26:44 | latency mode: api

❯ uvx llama-benchy \
  --base-url http://gx10-d2cf:8000/v1 \
  --model muse-glimmer-1.5 \
  --concurrency 1 4
llama-benchy (0.4.0)
Date: 2026-12-28 14:27:05
Benchmarking model: muse-glimmer-1.5 at http://gx10-d2cf:8000/v1
Concurrency levels: [1, 4]
Error loading tokenizer 'muse-glimmer-1.5': muse-glimmer-1.5 is not a local folder and is not a valid model identifier listed on 'https://huggingface.co/models'
If this is a private repository, make sure to pass a token having permission to this repo either by logging in with `hf auth login` or by passing `token=<your_token>` (lightweight tokenizer error: 401 Client Error. (Request ID: Root=1-6b3263a9-42de10b9142db9cd3af1d11a;6ddb5414-d309-46a8-849e-6406c1076cd6)

Repository Not Found for url: https://huggingface.co/muse-glimmer-1.5/resolve/main/tokenizer.json.
Please make sure you specified the correct `repo_id` and `repo_type`.
If you are trying to access a private or gated repo, make sure you are authenticated and your token has the required permissions.
For more details, see https://huggingface.co/docs/huggingface_hub/authentication
Invalid username or password.)
Falling back to 'gpt2' tokenizer as approximation.
Loading text from cache: /home/neo/.cache/llama-benchy/cc6a0b5782734ee3b9069aa3b64cc62c.txt
Total tokens available in text corpus: 159385
Warming up...
Warmup (User only) complete. Delta: 151 tokens (Server: 173, Local: 22)
Warmup (System+Probe) complete. Delta: 151 tokens (Server: 174, Local context: 22, Probe: 1)

Running coherence test...
Coherence test PASSED.
Measuring latency using mode: api...
Average latency (api): 2.79 ms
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



| model            |        test |      t/s (total) |        t/s (req) |        peak t/s |   peak t/s (req) |        ttfr (ms) |     est_ppt (ms) |    e2e_ttft (ms) |
|:-----------------|------------:|-----------------:|-----------------:|----------------:|-----------------:|-----------------:|-----------------:|-----------------:|
| muse-glimmer-1.5 | pp2048 (c1) | 3101.59 ± 165.20 | 3101.59 ± 165.20 |                 |                  |   604.34 ± 17.20 |   601.56 ± 17.20 |   702.20 ± 17.03 |
| muse-glimmer-1.5 |   tg32 (c1) |    87.04 ± 74.12 |    87.04 ± 74.12 | 157.51 ± 168.36 |  157.51 ± 168.36 |                  |                  |                  |
| muse-glimmer-1.5 | pp2048 (c4) |  3060.35 ± 11.29 | 1516.13 ± 810.14 |                 |                  | 1536.11 ± 624.86 | 1533.32 ± 624.86 | 1974.30 ± 451.18 |
| muse-glimmer-1.5 |   tg32 (c4) |     58.13 ± 6.51 |    61.93 ± 44.23 |    96.33 ± 5.73 |    81.30 ± 54.97 |                  |                  |                  |

llama-benchy (0.4.0)
date: 2026-12-28 14:27:05 | latency mode: api

❯ uvx llama-benchy \
  --base-url http://gx10-d2cf:8000/v1 \
  --model muse-glimmer-1.5 \
  --concurrency 1 4
llama-benchy (0.4.0)
Date: 2026-12-28 14:27:27
Benchmarking model: muse-glimmer-1.5 at http://gx10-d2cf:8000/v1
Concurrency levels: [1, 4]
Error loading tokenizer 'muse-glimmer-1.5': muse-glimmer-1.5 is not a local folder and is not a valid model identifier listed on 'https://huggingface.co/models'
If this is a private repository, make sure to pass a token having permission to this repo either by logging in with `hf auth login` or by passing `token=<your_token>` (lightweight tokenizer error: 401 Client Error. (Request ID: Root=1-6b3263c0-10d1b71374c859256231f113;29b5b367-c2c8-4c9e-8033-ca37859f03a7)

Repository Not Found for url: https://huggingface.co/muse-glimmer-1.5/resolve/main/tokenizer.json.
Please make sure you specified the correct `repo_id` and `repo_type`.
If you are trying to access a private or gated repo, make sure you are authenticated and your token has the required permissions.
For more details, see https://huggingface.co/docs/huggingface_hub/authentication
Invalid username or password.)
Falling back to 'gpt2' tokenizer as approximation.
Loading text from cache: /home/neo/.cache/llama-benchy/cc6a0b5782734ee3b9069aa3b64cc62c.txt
Total tokens available in text corpus: 159385
Warming up...
Warmup (User only) complete. Delta: 151 tokens (Server: 173, Local: 22)
Warmup (System+Probe) complete. Delta: 151 tokens (Server: 174, Local context: 22, Probe: 1)

Running coherence test...
Coherence test PASSED.
Measuring latency using mode: api...
Average latency (api): 2.68 ms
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



| model            |        test |     t/s (total) |        t/s (req) |       peak t/s |   peak t/s (req) |        ttfr (ms) |     est_ppt (ms) |    e2e_ttft (ms) |
|:-----------------|------------:|----------------:|-----------------:|---------------:|-----------------:|-----------------:|-----------------:|-----------------:|
| muse-glimmer-1.5 | pp2048 (c1) |  3029.44 ± 6.43 |   3029.44 ± 6.43 |                |                  |   605.62 ± 23.77 |   602.93 ± 23.77 |   704.03 ± 24.47 |
| muse-glimmer-1.5 |   tg32 (c1) |  175.76 ± 17.66 |   175.76 ± 17.66 | 324.24 ± 91.49 |   324.24 ± 91.49 |                  |                  |                  |
| muse-glimmer-1.5 | pp2048 (c4) | 3088.36 ± 42.45 | 1605.51 ± 913.15 |                |                  | 1488.28 ± 636.09 | 1485.59 ± 636.09 | 1932.13 ± 464.24 |
| muse-glimmer-1.5 |   tg32 (c4) |    53.15 ± 4.28 |    52.68 ± 43.05 |  101.00 ± 8.04 |    71.62 ± 57.42 |                  |                  |                  |

llama-benchy (0.4.0)
date: 2026-12-28 14:27:27 | latency mode: api

❯ uvx llama-benchy \
  --base-url http://gx10-d2cf:8000/v1 \
  --model muse-glimmer-1.5 \
  --concurrency 1 4 \
  --tg 512
llama-benchy (0.4.0)
Date: 2026-12-28 14:27:54
Benchmarking model: muse-glimmer-1.5 at http://gx10-d2cf:8000/v1
Concurrency levels: [1, 4]
Error loading tokenizer 'muse-glimmer-1.5': muse-glimmer-1.5 is not a local folder and is not a valid model identifier listed on 'https://huggingface.co/models'
If this is a private repository, make sure to pass a token having permission to this repo either by logging in with `hf auth login` or by passing `token=<your_token>` (lightweight tokenizer error: 401 Client Error. (Request ID: Root=1-6b3263da-2cef96a255302e6a3cf3bd42;41f240bf-2ee1-4533-85fa-5601a9320747)

Repository Not Found for url: https://huggingface.co/muse-glimmer-1.5/resolve/main/tokenizer.json.
Please make sure you specified the correct `repo_id` and `repo_type`.
If you are trying to access a private or gated repo, make sure you are authenticated and your token has the required permissions.
For more details, see https://huggingface.co/docs/huggingface_hub/authentication
Invalid username or password.)
Falling back to 'gpt2' tokenizer as approximation.
Loading text from cache: /home/neo/.cache/llama-benchy/cc6a0b5782734ee3b9069aa3b64cc62c.txt
Total tokens available in text corpus: 159385
Warming up...
Warmup (User only) complete. Delta: 151 tokens (Server: 173, Local: 22)
Warmup (System+Probe) complete. Delta: 151 tokens (Server: 174, Local context: 22, Probe: 1)

Running coherence test...
Coherence test PASSED.
Measuring latency using mode: api...
Average latency (api): 2.61 ms
Running test: pp=2048, tg=512, depth=0, concurrency=1
  Warmup (batch size 1)...
  Run 1/3 (batch size 1)...
  Run 2/3 (batch size 1)...
  Run 3/3 (batch size 1)...
Running test: pp=2048, tg=512, depth=0, concurrency=4
  Warmup (batch size 4)...
  Run 1/3 (batch size 4)...
  Run 2/3 (batch size 4)...
  Run 3/3 (batch size 4)...
Printing results in MD format:



| model            |        test |     t/s (total) |        t/s (req) |       peak t/s |   peak t/s (req) |        ttfr (ms) |     est_ppt (ms) |    e2e_ttft (ms) |
|:-----------------|------------:|----------------:|-----------------:|---------------:|-----------------:|-----------------:|-----------------:|-----------------:|
| muse-glimmer-1.5 | pp2048 (c1) | 3428.56 ± 23.54 |  3428.56 ± 23.54 |                |                  |   539.54 ± 24.60 |   536.93 ± 24.60 |   637.42 ± 25.88 |
| muse-glimmer-1.5 |  tg512 (c1) |   56.86 ± 29.79 |    56.86 ± 29.79 | 123.67 ± 58.36 |   123.67 ± 58.36 |                  |                  |                  |
| muse-glimmer-1.5 | pp2048 (c4) | 3062.32 ± 41.86 | 1584.04 ± 886.09 |                |                  | 1517.51 ± 645.40 | 1514.90 ± 645.40 | 1969.66 ± 475.37 |
| muse-glimmer-1.5 |  tg512 (c4) |  178.38 ± 82.81 |    66.89 ± 23.88 | 309.00 ± 44.64 |     98.00 ± 9.29 |                  |                  |                  |

llama-benchy (0.4.0)
date: 2026-12-28 14:27:54 | latency mode: api

❯ uvx llama-benchy \
  --base-url http://gx10-d2cf:8000/v1 \
  --model muse-glimmer-1.5 \
  --concurrency 1 4 \
  --tg 512
llama-benchy (0.4.0)
Date: 2026-12-28 14:33:54
Benchmarking model: muse-glimmer-1.5 at http://gx10-d2cf:8000/v1
Concurrency levels: [1, 4]
Error loading tokenizer 'muse-glimmer-1.5': muse-glimmer-1.5 is not a local folder and is not a valid model identifier listed on 'https://huggingface.co/models'
If this is a private repository, make sure to pass a token having permission to this repo either by logging in with `hf auth login` or by passing `token=<your_token>` (lightweight tokenizer error: 401 Client Error. (Request ID: Root=1-6b326543-6d3a9fa27f336b4558e4db8d;ec141466-9c92-4e0a-8d79-77eb14e5fdc8)

Repository Not Found for url: https://huggingface.co/muse-glimmer-1.5/resolve/main/tokenizer.json.
Please make sure you specified the correct `repo_id` and `repo_type`.
If you are trying to access a private or gated repo, make sure you are authenticated and your token has the required permissions.
For more details, see https://huggingface.co/docs/huggingface_hub/authentication
Invalid username or password.)
Falling back to 'gpt2' tokenizer as approximation.
Loading text from cache: /home/neo/.cache/llama-benchy/cc6a0b5782734ee3b9069aa3b64cc62c.txt
Total tokens available in text corpus: 159385
Warming up...
Warmup (User only) complete. Delta: 151 tokens (Server: 173, Local: 22)
Warmup (System+Probe) complete. Delta: 151 tokens (Server: 174, Local context: 22, Probe: 1)

Running coherence test...
Coherence test PASSED.
Measuring latency using mode: api...
Average latency (api): 3.08 ms
Running test: pp=2048, tg=512, depth=0, concurrency=1
  Warmup (batch size 1)...
  Run 1/3 (batch size 1)...
  Run 2/3 (batch size 1)...
  Run 3/3 (batch size 1)...
Running test: pp=2048, tg=512, depth=0, concurrency=4
  Warmup (batch size 4)...
  Run 1/3 (batch size 4)...
  Run 2/3 (batch size 4)...
  Run 3/3 (batch size 4)...
Printing results in MD format:



| model            |        test |      t/s (total) |        t/s (req) |       peak t/s |   peak t/s (req) |        ttfr (ms) |     est_ppt (ms) |    e2e_ttft (ms) |
|:-----------------|------------:|-----------------:|-----------------:|---------------:|-----------------:|-----------------:|-----------------:|-----------------:|
| muse-glimmer-1.5 | pp2048 (c1) | 3159.97 ± 174.75 | 3159.97 ± 174.75 |                |                  |   585.99 ± 34.28 |   582.91 ± 34.28 |   683.46 ± 34.43 |
| muse-glimmer-1.5 |  tg512 (c1) |     38.36 ± 1.88 |     38.36 ± 1.88 | 104.00 ± 27.65 |   104.00 ± 27.65 |                  |                  |                  |
| muse-glimmer-1.5 | pp2048 (c4) |  3092.46 ± 34.28 | 1588.53 ± 890.64 |                |                  | 1504.26 ± 633.78 | 1501.18 ± 633.78 | 1948.48 ± 461.83 |
| muse-glimmer-1.5 |  tg512 (c4) |   120.34 ± 15.98 |    47.19 ± 20.73 | 280.33 ± 73.49 |    79.33 ± 20.45 |                  |                  |                  |

llama-benchy (0.4.0)
date: 2026-12-28 14:33:54 | latency mode: api

❯ uvx llama-benchy \
  --base-url http://gx10-d2cf:8000/v1 \
  --model muse-glimmer-1.5 \
  --concurrency 1 4 \
  --tg 512
llama-benchy (0.4.0)
Date: 2026-12-28 14:35:59
Benchmarking model: muse-glimmer-1.5 at http://gx10-d2cf:8000/v1
Concurrency levels: [1, 4]
Error loading tokenizer 'muse-glimmer-1.5': muse-glimmer-1.5 is not a local folder and is not a valid model identifier listed on 'https://huggingface.co/models'
If this is a private repository, make sure to pass a token having permission to this repo either by logging in with `hf auth login` or by passing `token=<your_token>` (lightweight tokenizer error: 401 Client Error. (Request ID: Root=1-6b3265c5-1f889ffc4b754970381cad83;dbab2bb6-4dbc-47a7-847a-503a86023113)

Repository Not Found for url: https://huggingface.co/muse-glimmer-1.5/resolve/main/tokenizer.json.
Please make sure you specified the correct `repo_id` and `repo_type`.
If you are trying to access a private or gated repo, make sure you are authenticated and your token has the required permissions.
For more details, see https://huggingface.co/docs/huggingface_hub/authentication
Invalid username or password.)
Falling back to 'gpt2' tokenizer as approximation.
Loading text from cache: /home/neo/.cache/llama-benchy/cc6a0b5782734ee3b9069aa3b64cc62c.txt
Total tokens available in text corpus: 159385
Warming up...
Warmup (User only) complete. Delta: 151 tokens (Server: 173, Local: 22)
Warmup (System+Probe) complete. Delta: 151 tokens (Server: 174, Local context: 22, Probe: 1)

Running coherence test...
Coherence test PASSED.
Measuring latency using mode: api...
Average latency (api): 2.36 ms
Running test: pp=2048, tg=512, depth=0, concurrency=1
  Warmup (batch size 1)...
  Run 1/3 (batch size 1)...
  Run 2/3 (batch size 1)...
  Run 3/3 (batch size 1)...
Running test: pp=2048, tg=512, depth=0, concurrency=4
  Warmup (batch size 4)...
  Run 1/3 (batch size 4)...
  Run 2/3 (batch size 4)...
  Run 3/3 (batch size 4)...
Printing results in MD format:



| model            |        test |      t/s (total) |        t/s (req) |       peak t/s |   peak t/s (req) |        ttfr (ms) |     est_ppt (ms) |    e2e_ttft (ms) |
|:-----------------|------------:|-----------------:|-----------------:|---------------:|-----------------:|-----------------:|-----------------:|-----------------:|
| muse-glimmer-1.5 | pp2048 (c1) | 3160.40 ± 164.74 | 3160.40 ± 164.74 |                |                  |   588.31 ± 22.60 |   585.96 ± 22.60 |   686.35 ± 22.26 |
| muse-glimmer-1.5 |  tg512 (c1) |    187.27 ± 7.65 |    187.27 ± 7.65 | 209.67 ± 10.40 |   209.67 ± 10.40 |                  |                  |                  |
| muse-glimmer-1.5 | pp2048 (c4) |  3074.54 ± 46.41 | 1560.09 ± 881.29 |                |                  | 1509.47 ± 626.89 | 1507.11 ± 626.89 | 1948.25 ± 449.77 |
| muse-glimmer-1.5 |  tg512 (c4) |   138.99 ± 39.00 |    59.93 ± 24.59 | 285.33 ± 55.51 |    76.92 ± 19.17 |                  |                  |                  |

llama-benchy (0.4.0)
date: 2026-12-28 14:35:59 | latency mode: api

❯ uvx llama-benchy \
  --base-url http://gx10-d2cf:8000/v1 \
  --model muse-glimmer-1.5 \
  --concurrency 1 4 \
  --tg 512
llama-benchy (0.4.0)
Date: 2026-12-28 14:37:35
Benchmarking model: muse-glimmer-1.5 at http://gx10-d2cf:8000/v1
Concurrency levels: [1, 4]
Error loading tokenizer 'muse-glimmer-1.5': muse-glimmer-1.5 is not a local folder and is not a valid model identifier listed on 'https://huggingface.co/models'
If this is a private repository, make sure to pass a token having permission to this repo either by logging in with `hf auth login` or by passing `token=<your_token>` (lightweight tokenizer error: 401 Client Error. (Request ID: Root=1-6b32661f-0ed3dbbd23505eff28fc4391;01a4a063-c5ff-4271-98c4-bea17aed7bbb)

Repository Not Found for url: https://huggingface.co/muse-glimmer-1.5/resolve/main/tokenizer.json.
Please make sure you specified the correct `repo_id` and `repo_type`.
If you are trying to access a private or gated repo, make sure you are authenticated and your token has the required permissions.
For more details, see https://huggingface.co/docs/huggingface_hub/authentication
Invalid username or password.)
Falling back to 'gpt2' tokenizer as approximation.
Loading text from cache: /home/neo/.cache/llama-benchy/cc6a0b5782734ee3b9069aa3b64cc62c.txt
Total tokens available in text corpus: 159385
Warming up...
Warmup (User only) complete. Delta: 151 tokens (Server: 173, Local: 22)
Warmup (System+Probe) complete. Delta: 151 tokens (Server: 174, Local context: 22, Probe: 1)

Running coherence test...
Coherence test PASSED.
Measuring latency using mode: api...
Average latency (api): 8.41 ms
Running test: pp=2048, tg=512, depth=0, concurrency=1
  Warmup (batch size 1)...
  Run 1/3 (batch size 1)...
  Run 2/3 (batch size 1)...
  Run 3/3 (batch size 1)...
Running test: pp=2048, tg=512, depth=0, concurrency=4
  Warmup (batch size 4)...
  Run 1/3 (batch size 4)...
  Run 2/3 (batch size 4)...
  Run 3/3 (batch size 4)...
Printing results in MD format:



| model            |        test |     t/s (total) |        t/s (req) |       peak t/s |   peak t/s (req) |        ttfr (ms) |     est_ppt (ms) |    e2e_ttft (ms) |
|:-----------------|------------:|----------------:|-----------------:|---------------:|-----------------:|-----------------:|-----------------:|-----------------:|
| muse-glimmer-1.5 | pp2048 (c1) | 3068.62 ± 31.44 |  3068.62 ± 31.44 |                |                  |   639.33 ± 15.90 |   630.92 ± 15.90 |   738.67 ± 16.20 |
| muse-glimmer-1.5 |  tg512 (c1) |  137.61 ± 78.35 |   137.61 ± 78.35 | 158.00 ± 79.21 |   158.00 ± 79.21 |                  |                  |                  |
| muse-glimmer-1.5 | pp2048 (c4) | 3049.36 ± 44.08 | 1548.69 ± 858.54 |                |                  | 1530.11 ± 633.23 | 1521.70 ± 633.23 | 1973.59 ± 455.53 |
| muse-glimmer-1.5 |  tg512 (c4) |  112.04 ± 11.22 |    54.61 ± 27.20 | 263.67 ± 12.66 |    79.33 ± 15.13 |                  |                  |                  |

llama-benchy (0.4.0)
date: 2026-12-28 14:37:35 | latency mode: api

