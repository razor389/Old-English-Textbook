"""Compile selected A4 components twice in isolated directories, without promotion."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import argparse
import re
import subprocess

from build_full_book import ROOT, LUALATEX, read, sha, write_json

OUT = ROOT / "build/a4/components"
LAYOUT = "typesetting/book-layout.tex"


def compile_part(part):
    cid = part["component_id"]
    folder = OUT / cid
    folder.mkdir(parents=True, exist_ok=True)
    source = ROOT / part["sources"]["tex"]["path"]
    pdf = folder / source.with_suffix(".pdf").name
    for n in (1, 2):
        result = subprocess.run([str(LUALATEX), "-halt-on-error", "-interaction=nonstopmode",
                                 "-output-directory=" + str(folder), source.name],
                                cwd=source.parent, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        if result.returncode:
            print(cid, result.stdout.decode("utf8", "replace")[-1200:], flush=True)
            return None
    log = pdf.with_suffix(".log").read_text("utf8", errors="replace")
    warnings = re.findall(r"^(?:Overfull|Underfull|Missing character|LaTeX .*Warning|Package .*Warning|.*duplicate destination).*$",
                          log, re.M)
    pages = int(re.search(r"Output written on .*?\((\d+) pages?", log.replace("\n", ""))[1])
    print(cid, pages, warnings[:3], flush=True)
    record = {"component_id": cid, "pages": pages, "tex_sha256": sha(source),
              "layout_sha256": sha(LAYOUT), "candidate": pdf.relative_to(ROOT).as_posix(),
              "pdf_sha256": sha(pdf), "warnings": warnings}
    write_json(folder / "compile.json", record)
    return not warnings


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--jobs", type=int, default=4)
    parser.add_argument("components", nargs="*", help="Manifest IDs such as ch01/learner. Default is all 41.")
    args = parser.parse_args()
    parts = {p["component_id"]: p for p in read("book/contents.json")["components"]}
    targets = [parts[c] for c in dict.fromkeys(args.components or parts)]
    with ThreadPoolExecutor(max_workers=args.jobs) as pool:
        results = list(pool.map(compile_part, targets))
    return 0 if all(results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
