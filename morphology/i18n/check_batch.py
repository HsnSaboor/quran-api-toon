#!/usr/bin/env python3
"""Validate one translated batch file against its English source batch.

Usage: python3 morphology/i18n/check_batch.py <lang> <batch_XXX> [redo]

Checks: every id present, placeholders preserved, no ASCII double quote,
no newline, non-empty, and (for non-Latin-script languages) no leftover
Latin words outside placeholders.
"""
import json
import os
import re
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
PH = re.compile(r"\{(?:ref|ord|seg|ar|term)\d+\}")
NON_LATIN = {"ar", "ur", "bn", "ru", "ta", "hi", "zh"}


def main():
    lang, batch = sys.argv[1], sys.argv[2]
    redo = len(sys.argv) > 3 and sys.argv[3] == "redo"
    sub = "batches_redo" if redo else "batches"
    out_dir = lang + "_redo" if redo else lang
    src_path = os.path.join(BASE, sub, batch + ".jsonl")
    out_path = os.path.join(BASE, "templates", out_dir, batch + ".jsonl")
    src = {}
    with open(src_path, encoding="utf-8") as fh:
        for line in fh:
            row = json.loads(line)
            src[row["id"]] = row["en"]
    out = {}
    errors = []
    if not os.path.exists(out_path):
        print("MISSING FILE", out_path)
        return 1
    with open(out_path, encoding="utf-8") as fh:
        for ln, line in enumerate(fh, 1):
            line = line.strip()
            if not line:
                continue
            try:
                row = json.loads(line)
            except json.JSONDecodeError as e:
                errors.append("line %d: bad JSON (%s)" % (ln, e))
                continue
            out[row["id"]] = row["t"]
    for pid, en in src.items():
        if pid not in out:
            errors.append("%s: missing" % pid)
            continue
        t = out[pid]
        if not t.strip():
            errors.append("%s: empty" % pid)
        if '"' in t:
            errors.append("%s: ASCII double quote (use native quotes)" % pid)
        if "\n" in t:
            errors.append("%s: newline" % pid)
        if sorted(PH.findall(t)) != sorted(PH.findall(en)):
            errors.append("%s: placeholders %s != %s" %
                          (pid, sorted(PH.findall(t)), sorted(PH.findall(en))))
        if lang in NON_LATIN:
            leftover = re.sub(r"\{[a-z]+\d+\}", "", t)
            if re.search(r"[A-Za-z]{2,}", leftover):
                errors.append("%s: Latin leftover: %r" % (pid, leftover[:80]))
    extra = [pid for pid in out if pid not in src]
    for pid in extra:
        errors.append("%s: not in source batch" % pid)
    print("%s %s: %d/%d translated, %d errors" %
          (lang, batch, len(out), len(src), len(errors)))
    for e in errors[:40]:
        print("  " + e)
    if len(errors) > 40:
        print("  ... %d more" % (len(errors) - 40))
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
