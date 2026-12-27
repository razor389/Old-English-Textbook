"""Read-only editorial cross-check of the active course (Python 3.10+, stdlib)."""

from collections import Counter, defaultdict
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[3]


def read(path):
    return (ROOT / path).read_text(encoding="utf-8-sig")


def data(path):
    return json.loads(read(path))


def norm(text):
    plain = re.sub(r"<!--.*?-->|\*\*", "", text.replace(r"\*", "*"))
    return " ".join(plain.split())


def blocks(text, tag):
    fields = re.split(r"<!-- " + tag + r": (\S+) -->", text)
    return list(zip(fields[1::2], fields[2::2]))


def reconcile(label, expected, actual):
    a, b = Counter(expected), Counter(actual)
    duplicates = [x for x, count in a.items() if count > 1]
    if a != b or duplicates:
        raise ValueError(f"{label}: duplicates {duplicates}, missing {a-b}, extra {b-a}")


def prompts(path, tasks, key_ids, answer_tag="key"):
    student, key = (read(f"{path}/{file}.md") for file in ("student", "answer-key"))
    items, answers = blocks(student, "item"), blocks(key, answer_tag)
    reconcile(path + " items", tasks.keys(), [x for x, _ in items])
    reconcile(path + " key", key_ids, [x for x, _ in answers])
    for tid, body in items:
        if norm(tasks[tid]["prompt"]) not in norm(body):
            raise ValueError(f"{path}: prompt mismatch at {tid}")
    return student, key, dict(items), dict(answers)


def cook_sources():
    """Collate the source editors' evidence, retaining both records for I.4.18."""
    sources = defaultdict(list)
    for n in (1, 2, 3):
        path = (f"sources/transcriptions/cook-ex-{n:02d}.md" if n < 3
                else "sources/audits/unit01-source/exercise-3.md")
        for number, prompt in re.findall(r"^(\d+)\. (.+)$", read(path), re.M):
            sources[f"EX-I-{n:02d}-{int(number):02d}"].append(prompt)
    for i in (3, 5, *range(7, 19)):
        filename = {3: "exercise-4", 5: "exercise-5"}.get(i, "exercises-prompts")
        items = data(f"sources/audits/unit{i:02d}-source/{filename}.json")["items"]
        for item in items:
            tid = next(item[x] for x in ("source_item_id", "task_id", "item_id") if x in item)
            field = next(x for x in ("source_prompt", "original_english_prompt",
                                     "prompt_original", "prompt") if x in item)
            sources[tid].append(item[field])
    # Cook, Exercises p. 9 (PDF 17). The original Unit 11 inventory
    # missed the hook in the parenthetical hint. Check both witnesses.
    correction = data("docs/revisions/clauses-2026-12/source-amendments.json")["exercise"]
    tid = "EX-V-18-07"
    original, = sources[tid]
    if (correction["original_id"] != tid or original.count("(ācenned)") != 1
            or correction["exact_prompt"] != original.replace("(ācenned)", "(ācęnned)")):
        raise ValueError(f"{tid}: check the original transcript and scan correction")
    sources[tid] = [correction["exact_prompt"]]
    # VI.21.8 crosses the page. Cook, Exercises p. 11 (PDF 19)
    # continues the sentence with a comma after "people".
    tid = "EX-VI-21-08"
    original, = sources[tid]
    changes = data("docs/revisions/reports-2026-12/source-amendments.json")["changes"]
    correction, = (row for row in changes if row["id"] == tid)
    if (original != correction["before"] or original.count("people whose") != 1
            or correction["after"] != original.replace("people whose", "people, whose")):
        raise ValueError(f"{tid}: check the transcript against both printed pages")
    sources[tid] = [correction["after"]]
    # Cook 12 / PDF 20 joins wyrt- at line end to ruma.
    tid = "EX-VII-23-08"
    original, = sources[tid]
    changes = data("docs/revisions/word-order-2026-12/source-amendments.json")["changes"]
    correction, = (row for row in changes if row["id"] == tid)
    if (correction["before"], correction["after"]) != ("wyrttruma", "wyrtruma") or original.count("wyrttruma") != 1:
        raise ValueError(f"{tid}: check the divided word in the scan")
    sources[tid] = [original.replace(correction["before"], correction["after"])]
    notes = data("docs/revisions/word-families-2026-12/source-amendments.json")["corrections"]
    for tid, before, after in (("EX-VIII-26-01", "gewendan", "gewęndan"),
                               ("EX-VIII-27-06", "āhebban", "āhębban")):
        original, = sources[tid]
        note, = (row for row in notes if row["task_id"] == tid)
        corrected = original.replace(before, after)
        if (original.count(before) != 1 or note["original_text"] != original
                or note["corrected_text"] != corrected):
            raise ValueError(f"{tid}: check the printed verb hint")
        sources[tid] = [corrected]
    tid = "EX-IX-29-10"
    original, = sources[tid]
    notes = data("docs/revisions/negation-2026-12/source-amendments.json")["corrections"]
    note, = (row for row in notes if row.get("task_id") == tid)
    corrected = original.replace("leornungcniht", "leorningcniht")
    if (original.count("leornungcniht") != 1 or note["original_text"] != original
            or note["corrected_text"] != corrected):
        raise ValueError(f"{tid}: check the printed noun hint")
    sources[tid] = [corrected]
    # Restore five misread hints. All of Cook's English remains fixed.
    notes = data("docs/revisions/feast-2026-12/source-amendments.json")["corrections"]
    for item, old_hint, new_hint in [
        ("37-14", "(Israel)", "(Isræl)"),
        ("39-01", "(Israela)", "(Isræla)"),
        ("40-06", "(ūpāhębban)", "(ūpāhebban)"),
        ("41-08", "(dæghwāmlīc, 55)", "(dæghwāmlic, 55)"),
        ("42-03", "(palmtwīg, 47)", "(palmtwig, 47)"),
    ]:
        tid = f"EX-XII-XIII-{item}"
        original, = sources[tid]
        note, = (row for row in notes if row.get("task_id") == tid)
        corrected = original.replace(old_hint, new_hint)
        if (original.count(old_hint) != 1 or note["original_text"] != original
                or note["corrected_text"] != corrected):
            raise ValueError(f"{tid}: check the printed hint")
        sources[tid] = [corrected]
    return sources


def registers():
    lemmas = data("lexicon/entries.json")["lemmas"]
    result = {}
    for kind in ("form", "sense", "feature"):
        if kind == "feature":
            records = data("curriculum/grammar.json")["features"]
        else:
            records = [r for lemma in lemmas for r in lemma[kind + "s"]]
        result[kind] = {r[kind + "_id"]: r for r in records}
        if len(result[kind]) != len(records):
            raise ValueError(f"Duplicate {kind} ID")
    return result


def dependencies(chapter, tasks, student, register, counts):
    lines = defaultdict(list)
    for n, line in enumerate(student.splitlines(), 1):
        for payload in re.findall(r"<!-- (?:teaching|item): (.*?) -->", line):
            for label in payload.split():
                lines[label].append(n)
    for tid, task in tasks.items():
        late = []
        for kind, records in register.items():
            for mode in ("required", "tested"):
                for rid in task.get(f"{mode}_{kind}_ids", []):
                    record = records[rid]
                    stages = (record["recognition_taught_in"], record["production_taught_in"])
                    supplied = mode == "required" and chapter in record["supplied_in"]
                    if not supplied and not any(x and x <= chapter for x in stages):
                        raise ValueError(f"{tid}: no {mode} route for {rid}")
                    if mode == "required":
                        counts[kind] += 1
                    elif chapter in stages:
                        local = record.get("records_by_chapter", {}).get(chapter, record)
                        refs = [n for x in local.get("teaching_ids", []) for n in lines[x]]
                        if refs and min(refs) > min(lines[tid]):
                            late.append(f"{rid}@{min(refs)}")
        if late:
            print("  Check order", tid, *late)
            counts["order flags"] += 1
            counts["later links"] += len(late)


def main():
    register = registers()
    counts = Counter()
    path = "guides/pronunciation"
    practice = [t for g in data(f"{path}/coverage.json")["practice"] for t in g["items"]]
    prompts(path, {t["id"]: t for t in practice}, [t["id"] for t in practice], "answer")
    counts["guide"] = len(practice)
    all_ids = []
    inventory = data("sources/audits/course-map/inventory.json")["exercises"]
    sources = cook_sources()
    expected = [
        f"EX-{e['group'].replace(', ', '-')}-{e['exercise']:02d}-{i:02d}"
        for e in inventory for i in range(1, e["item_count"] + 1)
    ]
    reconcile("source IDs", expected, sources.keys())
    for i in range(1, 19):
        chapter = f"ch{i:02d}"
        path = "chapters/" + chapter
        contract = data(f"{path}/coverage.json")
        assigned = contract["assigned_items"]
        tasks = {t["task_id"]: t for t in assigned}
        all_ids.extend(t["task_id"] for t in assigned)
        keys = [t["key_id"] for t in assigned]
        if any(t["key_id"] != "KEY-" + t["task_id"] for t in assigned):
            raise ValueError(f"{chapter}: key ID attached to the wrong task")
        reconcile(chapter + " key list", keys, contract["key_item_ids"])
        student, key, items, answers = prompts(path, tasks, keys)
        order = [tasks[x]["key_id"] for x in items]
        cook = [x for x in items if x.startswith("EX-")]
        for tid in cook:
            if any(norm(text) != norm(tasks[tid]["prompt"]) for text in sources[tid]):
                raise ValueError(f"{tid}: source transcription mismatch")
        print(chapter, len(items), "tasks,", len(cook), "Cook,",
              len(contract["paradigms"]), "paradigms,",
              len(contract["new_material_examples"]), "new examples",
              "" if order == list(answers) else "(key reordered)")
        dependencies(chapter, tasks, student, register, counts)
        bare = norm(re.sub(r"\[\^[A-Za-z0-9]+\]|\*\*(?:Teacher|Merchant|Counsellor)\.\*\*", "", student))
        for span in contract["source_spans"]:
            text = norm(span.get("learner_text") or span["source_text"])
            if not text or text not in bare:
                raise ValueError(f"{chapter}: missing reading beginning {text[:40]}")
            counts["reading spans"] += 1
        if i >= 15:
            positions = [p["output_position_id"] for t in assigned for p in t["output_positions"]]
            for side in (student, key):
                reconcile(chapter + " outputs", positions, [x for x, _ in blocks(side, "output")])
            for tid, task in tasks.items():
                local = [p["output_position_id"] for p in task["output_positions"]]
                for body in (items[tid], answers[task["key_id"]]):
                    if [x for x, _ in blocks(body, "output")] != local:
                        raise ValueError(f"{tid}: misplaced or reordered output")
            counts["outputs"] += len(positions)
        if i >= 16:
            for tid in cook:
                task = tasks[tid]
                if task["tested_form_ids"] or task["tested_sense_ids"]:
                    continue
                first = answers[task["key_id"]].strip().splitlines()[0]
                if first and first in items[tid]:
                    n = len(task["tested_feature_ids"])
                    print("  Check supplied model", tid, n, "tested features")
                    counts["visible models"] += 1
                    counts["models with features"] += bool(n)
                    counts["feature links on models"] += n
    reconcile("global task IDs", all_ids, set(all_ids))
    reconcile("Cook", expected, [x for x in all_ids if x.startswith("EX-")])
    print(len(all_ids), "unit tasks,", len(inventory), "exercises,", len(expected), "Cook items")
    print(dict(counts))


if __name__ == "__main__":
    main()
