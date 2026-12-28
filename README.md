# b00b0-sparkrun

A collection of what is currently happening on the market — models and [sparkrun](https://github.com/spark-arena/sparkrun) recipes, benchmarked with llama-benchy on an ASUS Ascent GX10, in slightly local Polish conditions.

## Repository Structure

```
.sparkrun/
  registry.yaml           # sparkrun registry declaration
recipe-registry/          # recipes hosted here (.yaml), served as @arek/<recipe>
assets/
  llama-benchy-results/   # benchmark output files (.md), one per recipe
```

Recipes are named `<model>-<quant>[-<variant>].yaml`. Benchmark result files share the recipe name with a `.md` extension; results for recipes from other registries are prefixed with `@<registry>_`.

## Usage

### Add the registries

This repository is a sparkrun registry named `arek`:

```bash
sparkrun registry add https://github.com/arekborek/b00b0-sparkrun
```

The chisel recipe comes from its own registry:

```bash
sparkrun registry add https://github.com/yuanlin2004/chisel-spark-recipes
```

So does the `qwen3.8-flash-next-1x-dgx-spark` recipe:

```bash
sparkrun registry add https://github.com/ursuciprian/qwen3.8-flash-next-1x-dgx-spark
```

### Run a recipe

General form — `@<registry>/<recipe>`, with the host and the name the model is served under:

```bash
sparkrun run @<registry>/<recipe> --served-model-name <name>
```

Examples:

```bash
sparkrun run @arek/muse-glimmer-1.5-30b-nvfp4-dflash2 --hosts localhost --solo
sparkrun run @chisel/chisel-nvfp4-dflash2 --tp 1 --served-model-name qwen3.8-27b
sparkrun run @eugr/qwen3.8-flash-next-nvfp4-solo --served-model-name qwen3.8-flash-next
sparkrun run @qwen38-flashnext-1x/qwen3.8-flash-next-1x-dgx-spark --hosts localhost --solo
sparkrun run @eugr/qwen4-35b-nvfp4 --served-model-name qwen4-35b
sparkrun run @atlas/qwen4-35b-a3b-nvfp4-dflash2 --hosts localhost
```

Recipes run in the background — you can close the terminal after launch. Add `-v` for verbose output, and stop a recipe with `sparkrun stop`:

```bash
sparkrun -v run @experimental/qwen3.6-27b-fp8-dflash-512k-vllm
sparkrun stop   @experimental/qwen3.6-27b-fp8-dflash-512k-vllm
```

### Proxy

Run a single endpoint in front of all served models (backed by LiteLLM):

```bash
sparkrun proxy start
sparkrun proxy stop
sparkrun proxy models
sparkrun proxy status
```

### Search

```bash
sparkrun list -a | grep -E "qwen3.6.*(fp8|nvfp4)"
```

## Benchmark Results

All results on a single ASUS Ascent GX10 · `pp=2048, tg=32`.

Values are the max of per-run upper bounds (`mean + stdev`), excluding clear outliers.

| Recipe | Results | pp2048 c=1 | tg32 c=1 | pp2048 c=4 | tg32 c=4 |
|--------|---------|:----------:|:--------:|:----------:|:--------:|
| [qwen4-35b-nvfp4](https://github.com/eugr/spark-vllm-docker) | [📊](assets/llama-benchy-results/@eugr_qwen4-35b-nvfp4.md) | 6062.4 | 58.0 | 5952.7 | 112.4 |
| [qwen4-35b-a3b-nvfp4-dflash2](https://github.com/Atlas-Inf/sparkrun-recipes) | [📊](assets/llama-benchy-results/@atlas_qwen4-35b-a3b-nvfp4-dflash2.md) | 5078.6 | 84.7 | 5934.7 | 174.4 |
| [qwen4-35b-a3b-tensorfold-1x-dgx-spark](https://github.com/ursuciprian/qwen4-35b-a3b-dgx-spark) | [📊](assets/llama-benchy-results/@arek_qwen4-35b-a3b-tensorfold.md) | 4435.9 | 94.4 | 4262.6 | 69.5 |
| [muse-glimmer-1.5-30b-nvfp4-dflash2](recipe-registry/muse-glimmer-1.5-30b-nvfp4-dflash2.yaml) | [📊](assets/llama-benchy-results/muse-glimmer-1.5-30b-nvfp4-dflash2.md) | 3490.5 | 71* | 3130.8 | 64.6 |
| [chisel-nvfp4-dflash2](https://github.com/yuanlin2004/chisel-spark-recipes) | [📊](assets/llama-benchy-results/@chisel_chisel-nvfp4-dflash2.md) | 2279.1 | 47.8 | 1810.6 | 88.0 |
| [qwen3.8-flash-next-1x-dgx-spark](https://github.com/ursuciprian/qwen3.8-flash-next-1x-dgx-spark) | [📊](assets/llama-benchy-results/@qwen38-flashnext-1x_qwen3.8-flash-next-1x-dgx-spark.md) | 2269.8 | 69.4 | 2877.3 | 141.6 |
| [qwen3.8-flash-next-nvfp4-solo](https://github.com/eugr/spark-vllm-docker) | [📊](assets/llama-benchy-results/@eugr_qwen3.8-flash-next-nvfp4-solo.md) | 1735.6 | 47.6 | 1903.3 | 58.7 |

\* Harmonic mean of 4 runs at `tg=512`; highly variable with DFlash (38–187 t/s between runs).

## Acknowledgements

- [llama-benchy](https://github.com/eugr/llama-benchy) — benchmarking tool used to generate all results
- [spark-vllm-docker](https://github.com/eugr/spark-vllm-docker) — Docker images powering the vLLM containers
- [sparkrun](https://github.com/spark-arena/sparkrun) — recipe runner used to launch the models
- [qwen4-35b-a3b-dgx-spark](https://github.com/ursuciprian/qwen4-35b-a3b-dgx-spark) — source of the qwen4-35b-a3b-tensorfold recipe
- [qwen3.8-flash-next-1x-dgx-spark](https://github.com/ursuciprian/qwen3.8-flash-next-1x-dgx-spark) — source of the qwen3.8-flash-next-1x-dgx-spark recipe
- [chisel-spark-recipes](https://github.com/yuanlin2004/chisel-spark-recipes) — source of the chisel recipe used in the benchmark
- [Atlas sparkrun-recipes](https://github.com/Atlas-Inf/sparkrun-recipes) — source of the qwen4-35b-a3b-nvfp4-dflash2 recipe
- [vLLM: Muse Glimmer 1.5](https://vllm.ai/blog/2026-12-21-muse-glimmer-1-5) — source of the settings in the muse-glimmer-1.5 recipe
