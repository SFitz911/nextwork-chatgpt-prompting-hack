"""Run every prompt in prompts/ (in name order) through a local model and save the answers to outputs/.
A prompt file may contain a line '---FOLLOWUP---' to send follow-up turns in the same conversation (iterative prompting).
Usage: python run_prompts.py [prompt-name-substring]"""
import os, pathlib, sys, time
import ollama

MODEL = os.environ.get("MODEL", "qwen2.5:1.5b")
SYSTEM = os.environ.get("SYSTEM_FILE")


def run(path):
    turns = [t.strip() for t in path.read_text().split("---FOLLOWUP---")]
    msgs = [{"role": "system", "content": pathlib.Path(SYSTEM).read_text()}] if SYSTEM else []
    out = [f"# {path.stem}\n", f"_Model: {MODEL} (local, via Ollama), temperature 0.3_\n"]
    for i, t in enumerate(turns, 1):
        msgs.append({"role": "user", "content": t})
        t0 = time.time()
        r = ollama.chat(model=MODEL, messages=msgs, options={"temperature": 0.3, "num_predict": 700})
        a = r["message"]["content"].strip()
        msgs.append({"role": "assistant", "content": a})
        out += [f"## Turn {i}: prompt\n", "```text\n" + t + "\n```\n", f"## Turn {i}: response ({time.time() - t0:.0f}s)\n", a + "\n"]
    dst = pathlib.Path("outputs") / (path.stem + ".md")
    dst.parent.mkdir(exist_ok=True)
    dst.write_text("\n".join(out))
    print(f"wrote {dst} ({len(turns)} turn(s))")


if __name__ == "__main__":
    flt = sys.argv[1] if len(sys.argv) > 1 else ""
    for p in sorted(pathlib.Path("prompts").glob("*.md")):
        if flt in p.name:
            run(p)
