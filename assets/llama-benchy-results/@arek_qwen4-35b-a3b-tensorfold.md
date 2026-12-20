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

