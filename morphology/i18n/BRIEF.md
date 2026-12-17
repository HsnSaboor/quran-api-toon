# Morphology word-summaries translation brief

You are translating the English morphological analysis of Quranic words
into one target language. This is a scholarly dataset used by students,
teachers and researchers of the Quran, so the register is precise,
respectful and grammatical.

Working directory: `/home/saboor/code/quran-api-toon`

## What the source is

`morphology/word_summaries/*.toon` (English, 114 chapters, 77,429 entries)
explains each Quranic word: part of speech, verb form, person, gender,
number, mood, case, attached pronouns, root, and segment structure.
Example entry:

> The noun is masculine and is in the genitive case (...). The noun's
> triliteral root is ...

The whole corpus is generated from only **1,588 unique sentence templates**.
Translating those templates once gives the full corpus in a language.

## Source files

`morphology/i18n/batches/batch_001.jsonl` … `batch_011.jsonl`

Each line is a JSON object:

```json
{"id": "p0005", "n": 20858, "en": "The noun's triliteral root is {term1} ({ar1})."}
```

- `id` — the template id. Never change it.
- `n` — how many times it occurs (context only).
- `en` — the English template.

## Placeholders (critical)

Templates contain placeholders that are filled later with real values.
You must keep each placeholder **exactly as written**, with the same name
and the same number of occurrences. You may move them anywhere the target
grammar requires.

| Placeholder | Filled with | What to do |
|---|---|---|
| `{ord1}` | an ordinal for "word": `first` … `128th` | Leave the placeholder; you provide the ordinal forms separately (see below). |
| `{ref1}` | a verse reference such as `2:255` | Leave untouched. |
| `{seg1}` | a number (`2`–`5`) | Leave untouched. |
| `{ar1}`, `{ar2}`, `{ar3}` | an Arabic grammatical term, e.g. `مجرور`, `فعل ماض` | Leave untouched. It is already Arabic and is displayed to the reader. Do **not** translate, transliterate or delete it. |
| `{term1}`, `{term2}` | a Latin transliteration of an Arabic term or root, e.g. `qāf wāw lām`, `jār wa majrūr` | Leave untouched. |

The placeholders are inserted verbatim, so a template like
`The noun is masculine and is in the genitive case ({ar1}).`
becomes `... ({ar1})` with the Arabic term inside the parentheses.

## Output format

For every batch `batch_XXX.jsonl` write
`morphology/i18n/templates/<lang>/batch_XXX.jsonl`, one JSON object per line:

```json
{"id": "p0005", "t": "<translated template>"}
```

Rules:

- Same ids, same order is not required but every id of the source batch must
  appear exactly once.
- `t` is the translated template. No newlines.
- **Never use an ASCII double quote (`"`)** inside `t`; use the target
  language's own quotation marks («» „“ ”“ 「」 『』 etc.). The value is later
  embedded in a quoted data file.
- Do not add HTML tags. The source templates have none; markup is re-inserted
  around the placeholders automatically.
- Keep the sentence-final period (or the target language's normal end mark).
- Translate the English prose only. Do not translate the contents of
  placeholders.

## Ordinals

Also write `morphology/i18n/ordinals/<lang>.json`: a JSON object mapping
**all 128** English ordinal tokens from
`morphology/i18n/ordinals/_source_ordinals.txt` (`first`, `second`, …,
`128th`) to the ordinal form used with the target language's word for
"word", agreeing in gender with that word where the language requires it.
Arabic-style example: `"first": "الأولى"` (agreeing with الكلمة), and for
compound numbers use the correct Classical Arabic form
(`"21st": "الحادية والعشرون"`). The `{ord1}` placeholder appears only at the
start of a sentence whose subject is "word", so a single agreement form per
number is enough.

## Validation (required before you finish)

For each batch:

```
python3 morphology/i18n/check_batch.py <lang> batch_XXX
```

It reports missing ids, placeholder mismatches, ASCII quotes and (for
non-Latin scripts) leftover Latin words. Keep fixing until every batch
reports **0 errors**. Do not run `build.py apply` (the orchestrator does).

## Quality bar (S-tier)

- Use the terminology of recognised Quranic/Arabic grammar scholarship in
  the target language (for example Urdu: اسم، فعل، حرف، مرفوع، منصوب، مجرور،
  صیغہ، واحد، جمع، مذکر، مؤنث، مضاف، ضمیر). Prefer the traditional term over a
  literal calque.
- Be faithful: every English clause must survive; add nothing, drop nothing.
- Be natural: reorder clauses, split or merge as the target language
  requires; do not produce translationese.
- Be consistent: keep a glossary at `morphology/i18n/glossary/<lang>.md`.
  Read it first if it exists, update it when you settle a term.
- Person/gender/number phrases such as "third person masculine singular"
  must use the target language's standard grammatical labels.
- Arabic terms inside `{arN}` stay Arabic; do not duplicate their meaning
  awkwardly in the surrounding text, but a natural short gloss is fine.
- Translate yourself. Do not call any machine-translation API, library or
  external service.

## Do not touch

- `morphology/word_summaries/` (the English source)
- `morphology/i18n/batches/`
- `morphology/i18n/build.py`, `check_batch.py`
- other languages' files
