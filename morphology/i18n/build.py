#!/usr/bin/env python3
"""Morphology word_summaries i18n pipeline.

The English word summaries are generated from a closed set of sentence
patterns (3.5k unique). We translate every pattern once per language, then
rebuild every chapter file exactly.

Commands:
  extract                 build patterns.en.jsonl + batch files, verify round-trip
  apply --lang L [...]    rebuild morphology/word_summaries_L/ from templates
  validate --lang L       validate a language's template catalog
  status                  per-language completeness
"""
import argparse
import collections
import glob
import json
import os
import re
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
MORPH = os.path.dirname(BASE)
ROOT = os.path.dirname(MORPH)
SUMMARIES = os.path.join(MORPH, "word_summaries")

ORDINALS = [
    "first", "second", "third", "fourth", "fifth", "sixth", "seventh",
    "eighth", "ninth", "tenth", "eleventh", "twelfth", "thirteenth",
    "fourteenth", "fifteenth", "sixteenth", "seventeenth", "eighteenth",
    "nineteenth", "twentieth",
] + ["%d%s" % (n, "th" if 10 <= n % 100 <= 20 else {1: "st", 2: "nd", 3: "rd"}.get(n % 10, "th"))
     for n in range(21, 129)]
ORD_ALT = "|".join(re.escape(o) for o in sorted(ORDINALS, key=len, reverse=True))
ORD_SET = set(ORDINALS)

SLOT = re.compile(
    r"(?P<ref>\(\d+:\d+\))"
    r"|(?<=The )(?P<ord>%s)(?= word)" % ORD_ALT +
    r"|(?<=divided into )(?P<seg>\d+)(?= morphological segments)"
    r"|(?P<ar><span class=\\?\"at\\?\">[^<]*</span>)"
    r"|(?P<term><i class=\\?\"ab\\?\">[^<]*</i>)"
)
PLACEHOLDER = re.compile(r"\{(ref|ord|seg|ar|term)(\d+)\}")


def entries():
    """Yield (chapter, key, text) for every entry, in canonical order."""
    for path in sorted(glob.glob(os.path.join(SUMMARIES, "*.toon")),
                       key=lambda p: int(os.path.basename(p)[:-5])):
        chapter = int(os.path.basename(path)[:-5])
        with open(path, encoding="utf-8") as fh:
            for line in fh:
                m = re.match(r"^\s+(\d+:\d+:\d+):\"(.*)\"\s*$", line)
                if m:
                    yield chapter, m.group(1), m.group(2)


def tokenize(sentence):
    """Replace variable slots with canonical placeholders.

    Returns (pattern, values) where values is an ordered list of
    (kind, index, value).
    """
    counters = collections.Counter()
    values = []

    def repl(m):
        if m.group("ref"):
            kind, val = "ref", m.group("ref")
        elif m.group("ord"):
            kind, val = "ord", m.group("ord")
        elif m.group("seg"):
            kind, val = "seg", m.group("seg")
        elif m.group("ar"):
            kind = "ar"
            val = re.search(r">([^<]*)<", m.group("ar")).group(1)
        else:
            kind = "term"
            val = re.search(r">([^<]*)<", m.group("term")).group(1)
        counters[kind] += 1
        values.append((kind, counters[kind], val))
        return "{%s%d}" % (kind, counters[kind])

    return SLOT.sub(repl, sentence), values


def instantiate(template, values):
    """Fill placeholders positionally (by kind+index), not by order."""
    lookup = {(k, i): v for k, i, v in values}

    def repl(m):
        kind, idx = m.group(1), int(m.group(2))
        if (kind, idx) not in lookup:
            raise KeyError("missing value for %s%d" % (kind, idx))
        val = lookup[(kind, idx)]
        if kind == "ar":
            return '<span class=\\"at\\">' + val + "</span>"
        if kind == "term":
            return '<i class=\\"ab\\">' + val + "</i>"
        return val
    return PLACEHOLDER.sub(repl, template)


def placeholder_multiset(text):
    return collections.Counter(PLACEHOLDER.findall(text))


def cjk_tidy(text):
    """Drop spaces that sit between CJK characters or full-width punctuation."""
    cjk = (r"\u3000-\u303f\u3400-\u4dbf\u4e00-\u9fff"
           r"\uf900-\ufaff\uff00-\uffef")
    return re.sub(r"(?<=[%s])\s+(?=[%s])" % (cjk, cjk), "", text)


def load_lang(lang):
    """Load merged template catalog for a language: id -> template."""
    path = os.path.join(BASE, "templates", lang + ".jsonl")
    out = {}
    if os.path.exists(path):
        with open(path, encoding="utf-8") as fh:
            for line in fh:
                line = line.strip()
                if not line:
                    continue
                row = json.loads(line)
                out[row["id"]] = row["t"]
    return out


def load_ordinals(lang):
    path = os.path.join(BASE, "ordinals", lang + ".json")
    if not os.path.exists(path):
        return {}
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def cmd_extract(args):
    catalog_path = os.path.join(BASE, "patterns.en.jsonl")
    old = {}
    if args.keep_ids and os.path.exists(catalog_path):
        with open(catalog_path, encoding="utf-8") as fh:
            for line in fh:
                row = json.loads(line)
                old[row["en"]] = row["id"]
    patterns = collections.OrderedDict()  # pattern -> id
    counts = collections.Counter()
    next_new = [max([int(i[1:]) for i in old.values()] + [0]) + 1]

    def assign(pat):
        if pat in patterns:
            return patterns[pat]
        if pat in old:
            pid = old[pat]
        else:
            pid = "p%04d" % next_new[0]
            next_new[0] += 1
        patterns[pat] = pid
        return pid

    n_entries = n_sents = 0
    for chapter, key, text in entries():
        n_entries += 1
        for sent in re.split(r"(?<=\.)\s+", text):
            n_sents += 1
            pat, vals = tokenize(sent)
            if instantiate(pat, vals) != sent:
                raise SystemExit("round-trip failed for %s: %r" % (key, sent))
            assign(pat)
            counts[pat] += 1
    # full-file round-trip check
    rebuilt = {}
    for chapter, key, text in entries():
        sents = []
        for sent in re.split(r"(?<=\.)\s+", text):
            pat, vals = tokenize(sent)
            sents.append(instantiate(pat, vals))
        rebuilt[key] = " ".join(sents)
        if rebuilt[key] != text:
            raise SystemExit("entry round-trip failed for %s" % key)

    os.makedirs(os.path.join(BASE, "batches"), exist_ok=True)
    with open(catalog_path, "w", encoding="utf-8") as fh:
        for pat, pid in patterns.items():
            fh.write(json.dumps({"id": pid, "n": counts[pat], "en": pat},
                                ensure_ascii=False) + "\n")

    # batch files, ordered by frequency so the most reused patterns come first
    ordered = sorted(patterns.items(), key=lambda kv: -counts[kv[0]])
    batch_size = args.batch_size

    def write_batches(items, directory):
        os.makedirs(os.path.join(BASE, directory), exist_ok=True)
        for stale in glob.glob(os.path.join(BASE, directory, "batch_*.jsonl")):
            os.remove(stale)
        for i in range(0, len(items), batch_size):
            chunk = items[i:i + batch_size]
            name = "batch_%03d.jsonl" % (i // batch_size + 1)
            with open(os.path.join(BASE, directory, name), "w",
                      encoding="utf-8") as fh:
                for pat, pid in chunk:
                    fh.write(json.dumps({"id": pid, "n": counts[pat],
                                        "en": pat.replace('\\"', '"')},
                                        ensure_ascii=False) + "\n")

    write_batches(ordered, "batches")
    old_ids = set(old.values())
    redo = [(pat, pid) for pat, pid in ordered if pid not in old_ids]
    write_batches(redo, "batches_redo")

    print("entries:", n_entries, "sentences:", n_sents,
          "unique patterns:", len(patterns),
          "batches:", (len(ordered) + batch_size - 1) // batch_size,
          "redo patterns:", len(redo))


def cmd_validate(args):
    lang = args.lang
    patterns = collections.OrderedDict()
    with open(os.path.join(BASE, "patterns.en.jsonl"), encoding="utf-8") as fh:
        for line in fh:
            row = json.loads(line)
            patterns[row["id"]] = row["en"]
    tmpl = load_lang(lang)
    missing = [pid for pid in patterns if pid not in tmpl]
    extra = [pid for pid in tmpl if pid not in patterns]
    bad_ph, empty, same, unsafe = [], [], [], []
    for pid, en in patterns.items():
        t = tmpl.get(pid)
        if t is None:
            continue
        if not t.strip():
            empty.append(pid)
        elif '"' in t or "\n" in t:
            unsafe.append(pid)
        elif placeholder_multiset(t) != placeholder_multiset(en):
            bad_ph.append(pid)
        elif t.strip() == en.strip():
            same.append(pid)
    lat = []
    if args.non_latin:
        for pid, t in tmpl.items():
            stripped = PLACEHOLDER.sub("", t)
            if re.search(r"[A-Za-z]{2,}", stripped):
                lat.append(pid)
    print("%s: translated %d/%d, missing %d, extra %d, bad placeholders %d, "
          "empty %d, identical %d, latin-leftover %d, unsafe-quote %d" %
          (lang, len(tmpl), len(patterns), len(missing), len(extra),
           len(bad_ph), len(empty), len(same), len(lat), len(unsafe)))
    for label, ids in (("missing", missing), ("extra", extra),
                       ("bad_ph", bad_ph), ("empty", empty),
                       ("identical", same), ("latin", lat),
                       ("unsafe", unsafe)):
        if ids:
            print("  %s: %s%s" % (label, " ".join(ids[:20]),
                                  " ..." if len(ids) > 20 else ""))
    return 1 if (missing or extra or bad_ph or empty or lat or unsafe) else 0


def cmd_merge(args):
    lang = args.lang
    catalog = {}
    with open(os.path.join(BASE, "patterns.en.jsonl"), encoding="utf-8") as fh:
        for line in fh:
            row = json.loads(line)
            catalog[row["id"]] = row["en"]
    out = {}
    for directory in (lang, lang + "_redo"):
        for path in sorted(glob.glob(os.path.join(BASE, "templates", directory,
                                                 "batch_*.jsonl"))):
            with open(path, encoding="utf-8") as fh:
                for line in fh:
                    line = line.strip()
                    if line:
                        row = json.loads(line)
                        if row["id"] in catalog:
                            out[row["id"]] = row["t"]
    os.makedirs(os.path.join(BASE, "templates"), exist_ok=True)
    with open(os.path.join(BASE, "templates", lang + ".jsonl"), "w",
              encoding="utf-8") as fh:
        for pid in sorted(out):
            fh.write(json.dumps({"id": pid, "t": out[pid]},
                                ensure_ascii=False) + "\n")
    print("%s: merged %d templates (catalog %d)" %
          (lang, len(out), len(catalog)))


def cmd_apply(args):
    lang = args.lang
    patterns = {}
    with open(os.path.join(BASE, "patterns.en.jsonl"), encoding="utf-8") as fh:
        for line in fh:
            row = json.loads(line)
            patterns[row["id"]] = row["en"]
    tmpl = load_lang(lang)
    missing = [pid for pid in patterns if pid not in tmpl]
    if missing:
        raise SystemExit("%s: %d patterns untranslated, e.g. %s" %
                         (lang, len(missing), " ".join(missing[:10])))
    by_en = {en: pid for pid, en in patterns.items()}
    ordinals = load_ordinals(lang)
    missing_ord = [o for o in ORDINALS if o not in ordinals]
    if missing_ord:
        raise SystemExit("%s: missing %d ordinals, e.g. %s" %
                         (lang, len(missing_ord), missing_ord[:8]))

    out_dir = os.path.join(MORPH, "word_summaries_" + lang)
    os.makedirs(out_dir, exist_ok=True)
    chapters = collections.OrderedDict()
    for chapter, key, text in entries():
        sents = []
        for sent in re.split(r"(?<=\.)\s+", text):
            pat, vals = tokenize(sent)
            t = tmpl[by_en[pat]]
            vals = [(k, i, ordinals[v] if k == "ord" else v) for k, i, v in vals]
            sents.append(instantiate(t, vals))
        chapters.setdefault(chapter, []).append(
            '  %s:"%s"' % (key, cjk_tidy(" ".join(sents)) if lang == "zh" else " ".join(sents)))

    for chapter, lines in chapters.items():
        path = os.path.join(out_dir, "%d.toon" % chapter)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write("word_summaries_chapter_%d:\n" % chapter)
            fh.write("\n".join(lines))
    print("%s: wrote %d chapters to %s" % (lang, len(chapters), out_dir))


def cmd_fix(args):
    lang = args.lang
    path = os.path.join(BASE, "templates", lang + ".jsonl")
    corrections = {}
    cpath = os.path.join(BASE, "review", lang + ".jsonl")
    if os.path.exists(cpath):
        with open(cpath, encoding="utf-8") as fh:
            for line in fh:
                line = line.strip()
                if line:
                    row = json.loads(line)
                    corrections[row["id"]] = row["t"]
    rows = []
    applied = 0
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line:
                continue
            row = json.loads(line)
            if row["id"] in corrections:
                row["t"] = corrections[row["id"]]
                applied += 1
            rows.append(row)
    with open(path, "w", encoding="utf-8") as fh:
        for row in rows:
            fh.write(json.dumps(row, ensure_ascii=False) + "\n")
    print("%s: applied %d/%d corrections" % (lang, applied, len(corrections)))


def cmd_status(args):
    tmpl = load_lang(args.lang) if args.lang else {}
    total = 0
    with open(os.path.join(BASE, "patterns.en.jsonl"), encoding="utf-8") as fh:
        total = sum(1 for _ in fh)
    if args.lang:
        print("%s: %d/%d" % (args.lang, len(tmpl), total))
        return 0
    langs = sorted(os.path.basename(p)[:-6] for p in
                   glob.glob(os.path.join(BASE, "templates", "*.jsonl")))
    for lang in langs:
        print("%s: %d/%d" % (lang, len(load_lang(lang)), total))


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("extract")
    p.add_argument("--batch-size", type=int, default=150)
    p.add_argument("--keep-ids", action="store_true",
                   help="reuse ids of unchanged patterns from the existing catalog")
    p.set_defaults(fn=cmd_extract)
    p = sub.add_parser("validate")
    p.add_argument("--lang", required=True)
    p.add_argument("--non-latin", action="store_true")
    p.set_defaults(fn=cmd_validate)
    p = sub.add_parser("apply")
    p.add_argument("--lang", required=True)
    p.set_defaults(fn=cmd_apply)
    p = sub.add_parser("merge")
    p.add_argument("--lang", required=True)
    p.set_defaults(fn=cmd_merge)
    p = sub.add_parser("fix")
    p.add_argument("--lang", required=True)
    p.set_defaults(fn=cmd_fix)
    p = sub.add_parser("status")
    p.add_argument("--lang")
    p.set_defaults(fn=cmd_status)
    args = ap.parse_args()
    sys.exit(args.fn(args) or 0)


if __name__ == "__main__":
    main()
