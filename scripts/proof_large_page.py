"""Reflow Unit 1 and the complete Þ / Ð section from the course TeX.

Run from the project root. Outputs are candidates under build/large-page.
No page breaks or source content are copied back to the small edition.
"""
import argparse
import hashlib
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TYPE = ROOT / "typesetting"
OUT = ROOT / "build" / "large-page"
FORMATS = {"letter": (215.9, 279.4, 26, 24), "a4": (210, 297, 25, 23)}
SOURCES = {
    "lesson": TYPE / "ch01/chapter-01.tex",
    "key": TYPE / "ch01/answer-key.tex",
    "dictionary": TYPE / "glossaries/old-english.tex",
}


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def table_width(match, measure):
    """Give the extra width to the data, leaving the case column compact."""
    row = match[0]
    sizes = list(map(float, re.findall(r"p\{([0-9.]+)mm\}", row)))
    if not sizes:
        raise ValueError(row)
    # Same 4pt cell padding and @{} edges as the course tables.
    free = measure - (len(sizes) - 1) * 8 * 25.4 / 72.27 - .55
    if sizes[0] == 24 and len(sizes) == 4:
        weights = [31, 39, 47, 42]  # noun, meaning, diagnostics, pattern
    elif sizes[0] == 22 and len(sizes) == 5:
        weights = [25, 32, 32, 32, 32]
    else:
        weights = sizes
    widths = iter(f"p{{{free*x/sum(weights):.3f}mm}}" for x in weights)
    return re.sub(r"p\{[0-9.]+mm\}", lambda _: next(widths), row)


def split_exercises(text, kind):
    # Short lists read down one column and then the next. Keep each title
    # with its list. Paragraphs and tables elsewhere retain their natural flow.
    start = text.index(r"\subsection*{Group I, Exercise 1}")
    end = text.rindex(r"\reserve", start, text.index(r"\section*{14."))
    lists = text[start:end]
    if kind == "lesson":
        groups = re.split(r"(?=\\subsection\*\{Group I, Exercise \d+\})", lists)
        balanced = []
        for group in filter(None, groups):
            heading, rest = group.split("\n", 1)
            rest = rest.replace(r"\reserve{4\baselineskip}", "")
            balanced.append(r"\reserve{15\baselineskip}" + "\n" + heading +
                            "\n\\parallelstart\n" + rest + "\n\\parallelstop\n")
        lists = "".join(balanced)
    else:
        # The individual explanations make sense as units on either side
        # of a column break. Also keep each group's directions with its heading.
        lists = (r"\parallelstart\interlinepenalty=10000" + "\n" +
                 lists + "\n\\parallelstop\n")
    return text[:start] + lists + text[end:]


def short_frames(text):
    """Keep each sentence, frame and supplied verb together in the same column."""
    first = text.rindex(r"\reserve", 0, text.index("% item: CH01-CASE01"))
    end = text.rindex(r"\reserve", first, text.index(r"\section*{13."))
    parts = re.split(r"\\reserve\{[79]\\baselineskip\}\s*", text[first:end])[1:]
    assert len(parts) == 10
    frames = ["\\parallelstart"]
    for i, part in enumerate(parts, 1):
        assert f"% item: CH01-CASE{i:02}" in part
        frames.append(r"\par\addvspace{6pt}\noindent\begin{minipage}[t]{\linewidth}"
                      "\n\\raggedright\\setlength{\\parskip}{2pt}\n" +
                      part.rstrip() + "\n\\end{minipage}\\par")
    frames.append("\\parallelstop\n")
    return text[:first] + "\n".join(frames) + text[end:]


def unit(master, kind, measure, size):
    text = re.sub(r"\\begin\{(?:longtable|tabular)\}[^\n]+",
                  lambda m: table_width(m, measure), master)
    text = split_exercises(text, kind)
    if kind == "lesson":
        text = short_frames(text)
        # Let reference blocks begin on fresh pages if they need the space.
        # A4 can fit the reading and the entire help table on one page.
        reserve = "43" if size == "a4" else "11"
        text = text.replace(r"\section*{16. The first day of Creation}",
                            r"\reserve{" + reserve + r"\baselineskip}\section*{16. The first day of Creation}")
        text = text.replace(r"\subsection*{Questions and translation}",
                            r"\reserve{9\baselineskip}\subsection*{Questions and translation}")
        text = text.replace(r"\itempara{5}{Give only the bold noun",
                            r"\reserve{10\baselineskip}\itempara{5}{Give only the bold noun")
        # Long strings of short exercise paragraphs already have their own gap.
        text = text.replace(r"\section*{11. Forms and agreement}",
                            r"\section*{11. Forms and agreement}\setlength{\parskip}{1.4pt}")
        text = text.replace(r"\section*{15. Short readings}",
                            r"\section*{15. Short readings}\setlength{\parskip}{3.2pt}")
        if size == "letter":
            text = text.replace(r"\section*{17. Review}",
                                r"\reserve{20\baselineskip}\section*{17. Review}")
        # Set the notes apart from the main lesson without reducing body size.
        text = text.replace(r"\section*{Source notes}",
                            "\\section*{Source notes}\n\\fontsize{10}{12.5}\\selectfont\n\\parallelstart")
        text = text.replace(r"\end{document}", "\\parallelstop\n\\end{document}")
        # Keep the number label for darkness with its short table.
        text = text.replace(r"\textbf{ðīestru}" + "\n% mdparagraph:",
                            r"\textbf{ðīestru}\par\nobreak" + "\n% mdparagraph:")
    else:
        text = text.replace(r"\section*{14. Composition}",
                            r"\section*{14. Composition}\setlength{\parskip}{1.4pt}")
        # Short answers and their explanations travel together.
        text = text.replace("In the original passage,", r"\interlinepenalty=10000 In the original passage,")
    # Use the original identifiers as an independent order check.
    assert re.findall(r"^% (?:item|key|teaching): .+$", text, re.M) == re.findall(
        r"^% (?:item|key|teaching): .+$", master, re.M)
    return text


def dictionary(master):
    """Only the selected alphabetical division, including every pointer."""
    pre = master.split(r"\begin{document}", 1)[0]
    body = master.split(r"\subsection*{Þ / Ð}", 1)[1]
    body = body[:body.index(r"\pdfbookmark")]
    assert r"\textbf{ðīestru}" in body
    body = body.replace(r"\needspace{3", r"\needspace{2")
    return pre + r"""
\begin{document}
\addfontfeatures{Ligatures=TeXOff}
\raggedright
\booktitle{OLD ENGLISH–ENGLISH}{Þ / Ð}
\fontsize{10.5}{13.2}\selectfont
\setlength{\parskip}{2.3pt}
\begin{multicols}{2}
""" + body + r"""
\end{multicols}
\end{document}
"""


def make(size, kind):
    w, h, inner, outer = FORMATS[size]
    layout = (TYPE / "book-layout.tex").read_text("utf-8")
    geometry = (f"paperwidth={w}mm,paperheight={h}mm,inner={inner}mm,outer={outer}mm,"
                "top=23mm,bottom=20mm,headheight=15pt,headsep=6mm,footskip=9mm")
    layout, number = re.subn(r"paperwidth=[^\]]+(?=\]\{geometry\})", geometry, layout)
    assert number == 1
    layout += "\n" + (TYPE / "large-page/setting.tex").read_text("utf-8")
    folder = OUT / size
    folder.mkdir(parents=True, exist_ok=True)
    source = SOURCES[kind]
    master = source.read_text("utf-8-sig")
    text = dictionary(master) if kind == "dictionary" else unit(master, kind, w-inner-outer, size)
    assert text.count(r"\input{../book-layout.tex}") == 1
    text = text.replace(r"\input{../book-layout.tex}", layout)
    name = f"{kind}-{size}"
    tex = folder / (name + ".tex")
    tex.write_text(text, encoding="utf-8", newline="\n")
    for _ in range(2):
        proc = subprocess.run(["lualatex", "-interaction=nonstopmode", "-halt-on-error",
                               tex.name], cwd=folder, stdout=subprocess.PIPE)
        if proc.returncode:
            raise RuntimeError(proc.stdout.decode("utf8", "replace")[-1500:])
    log = tex.with_suffix(".log").read_text("utf-8", errors="replace")
    warnings = re.findall(r"^(?:Overfull|Underfull|Missing character|LaTeX .*Warning|Package .*Warning).*$",
                          log, re.M)
    count = int(re.search(r"Output written on .*?\((\d+) pages?", log.replace("\n", ""))[1])
    result = dict(source=source.relative_to(ROOT).as_posix(), source_sha256=sha(source),
                  paper_mm=[w, h], pages=count, pdf_sha256=sha(tex.with_suffix(".pdf")),
                  warnings=warnings)
    print(name, count, warnings[:5], flush=True)
    tex.with_suffix(".json").write_text(json.dumps(result, indent=2) + "\n", "utf-8")
    return not warnings


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--size", choices=FORMATS)
    parser.add_argument("--part", choices=SOURCES)
    args = parser.parse_args()
    results = [make(s, p) for s in ([args.size] if args.size else FORMATS)
               for p in ([args.part] if args.part else SOURCES)]
    raise SystemExit(0 if all(results) else 1)
