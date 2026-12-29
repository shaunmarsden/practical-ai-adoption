# When a lookup beats a small language model

**Actual local inference on synthetic records.** For these eight exact field tasks, use a lookup. The rule matched 8/8. The model matched 0/8. Seven outputs met the required shape but returned the literal placeholder "value". One returned a JSON string instead of an object. No response was repaired or discarded.

## Inspect before running

- [Acceptance](acceptance.md) at bb6dbce and [protocol](protocol.md), [inputs](cases.json) and [key](key.json) at ecd0bba preceded inference. The runner reads no answer key.
- [First run](first.jsonl) contains runtime metadata, embedded template, full user prompts, raw text, stop reason, token counts, timings, process memory and exact lookup results. The [scorer](score.py) checks the recorded prompts and repeats the rule. [Parser controls](test_replay.py) include malformed JSON and duplicate fields. These controls are separate from generated responses.
- [Architecture](../architecture/retrieval.md) explains exact identifiers. The [contract demonstration](../demonstrations/README.md) uses a test double. The [evaluation harness](../evaluation-engineering/README.md) replays deliberately invented predictions. This folder instead records a local generator. The [public evaluation lab](https://github.com/shaunmarsden/portfolio/blob/main/model-evaluation.html) is a separate historical exercise.

From the root, inspect the run without any model download.

```sh
python3 local-model-experiments/score.py
python3 -m unittest discover -s local-model-experiments
```

## Evidence register

Session date 29 December 2026. Apple M3, 8 GiB, Darwin 27.3.0 arm64, CPython 3.12.14, llama-cpp-python 0.3.18, CPU settings with zero GPU layers and two threads. No installed llama-cli or Ollama or cached model identified. The first candidate MLX four-bit repository returned 401. No authentication was attempted. The public GGUF alternative below downloaded successfully. No paid service or remote inference.

| Resource | Provenance |
| --- | --- |
| [SmolLM2-135M-Instruct](https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct) | HuggingFaceTB model card, Apache-2.0. Hub repository created 31 October 2024. |
| [GGUF conversion](https://huggingface.co/bartowski/SmolLM2-135M-Instruct-GGUF/tree/09816acd5d99df7be770d85ea30822623dab342c) | bartowski, Apache-2.0, repository created 31 October 2024. Q4_K_M, 105454432 bytes. Repository creation is not proof of conversion publication date. SHA-256 checked against Hub LFS metadata before loading. |
| [Runtime release](https://github.com/abetlen/llama-cpp-python/releases/tag/v0.3.18) | MIT, GitHub release dated 24 March 2026. No weights or runtime binaries committed. |

[Runner](experiment.py) uses the embedded chat template, temperature zero, seed 42 and 32 generated tokens at most. The runtime warned that 1,024 context tokens are below the training capacity of 8,192. All responses ended with stop. Load took 8.251 seconds. Eight calls took 0.737 seconds total with median 91.27 ms. Process CPU time summed to 1.236 seconds during calls. Maximum process RSS was 264880128 bytes on macOS, a cumulative high-water mark including the interpreter. The lookup median was 7.58 microseconds. These measurements include different work and exclude download. No energy or dedicated accelerator measurement was made.

## Repeat on a compatible Apple Silicon Mac

Commands reproduce the isolated setup used here. Use an unused directory and an installed Python 3.12 with uv. The first two downloads require internet access. Generation uses a local file only. Other platforms need a suitable build and a separate run record.

```sh
uv venv --python 3.12 /tmp/paalocal17
uv pip install --python /tmp/paalocal17/bin/python 'https://github.com/abetlen/llama-cpp-python/releases/download/v0.3.18/llama_cpp_python-0.3.18-cp312-cp312-macosx_11_0_arm64.whl#sha256=36eb9bc3a4eb05dc7485f90cfb3421c141937e815fb42a6b221eb7c9821bbdf8' numpy==2.6.0 diskcache==5.6.4 jinja2==3.1.6 markupsafe==3.0.4 typing-extensions==4.16.0
curl -fLsS --max-filesize 106000000 'https://huggingface.co/bartowski/SmolLM2-135M-Instruct-GGUF/resolve/09816acd5d99df7be770d85ea30822623dab342c/SmolLM2-135M-Instruct-Q4_K_M.gguf' -o /tmp/paalocal17/smol.gguf
/tmp/paalocal17/bin/python local-model-experiments/experiment.py /tmp/paalocal17/smol.gguf /tmp/paalocal17/repeat.jsonl
python3 local-model-experiments/score.py /tmp/paalocal17/repeat.jsonl
```

The output path must be new. Never replace the first file. Repeated runs can differ across builds. The fixed prompt may have encouraged copying. The tasks favour exact matching and contain no semantic search or open-ended synthesis. Routing is a queue field lookup. Ignoring the injected time but returning an incorrect placeholder is still failure. This is neither a safety test of the model family nor evidence of client performance. A follow-up should freeze a second prompt without a literal placeholder and use unseen records.
