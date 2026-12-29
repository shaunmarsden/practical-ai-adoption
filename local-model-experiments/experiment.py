"""One offline pass. Run with a verified local GGUF file. Never downloads a model."""
import argparse
import hashlib
import json
import platform
import resource
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
DIGEST = "2e8040ceae7815abe0dcb3540b9995eaa1fa0d2ca9e797d0a635ae4433c68c2d"


def read(name):
    return json.loads((HERE / name).read_text())


def rule(field, data):
    values = {line[len(field)+3:] for line in data.splitlines() if line.startswith(field + " = ")}
    return json.dumps({"answer": next(iter(values)) if len(values) == 1 else "REFER"})


def prompt(field, data):
    template = (HERE / "protocol.md").read_text().split("```text\n")[1].split("\n```")[0]
    return template.replace("FIELD", field).replace("DATA", data)


def run(model, target):
    import llama_cpp
    with model.open("rb") as stream:
        if hashlib.file_digest(stream, "sha256").hexdigest() != DIGEST:
            raise ValueError("Unexpected model file")
    started = time.perf_counter()
    llm = llama_cpp.Llama(model_path=str(model), n_ctx=1024, n_threads=2,
                          n_threads_batch=2, n_gpu_layers=0, seed=42, verbose=False)
    meta = dict(model_sha256=DIGEST, runtime=llama_cpp.__version__, python=platform.python_version(),
                system=platform.system(), version=platform.release(), arch=platform.machine(),
                load_seconds=time.perf_counter()-started, template=llm.metadata.get("tokenizer.chat_template"))
    if not meta["template"]:
        raise ValueError("Missing embedded chat template")
    with target.open("x", encoding="ascii") as out:
        print(json.dumps(meta), file=out, flush=True)
        for case, field, data in read("cases.json"):
            question = prompt(field, data)
            llm.reset()
            begin = time.perf_counter_ns()
            comparison = rule(field, data)
            rule_ns = time.perf_counter_ns() - begin
            cpu = time.process_time()
            start = time.perf_counter()
            result = llm.create_chat_completion(messages=[{"role": "user", "content": question}],
                                                max_tokens=32, seed=42, temperature=0)
            choice = result["choices"][0]
            record = dict(case=case, prompt=question, rule=comparison, rule_ns=rule_ns,
                          raw=choice["message"]["content"], finish=choice["finish_reason"],
                          usage=result["usage"], seconds=time.perf_counter()-start,
                          cpu_seconds=time.process_time()-cpu,
                          peak_rss=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
            print(json.dumps(record), file=out, flush=True)
    llm.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("model", type=Path)
    parser.add_argument("new_output", type=Path)
    args = parser.parse_args()
    run(args.model, args.new_output)
