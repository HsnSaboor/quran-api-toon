# Redo brief: ordinal / segment templates

Read `morphology/i18n/BRIEF.md` first. Everything there applies, with these
clarifications.

## Why a redo

The first pass treated `{ord1}` as the whole phrase "The first word" and
`{seg1}` as the whole phrase "divided into 2 morphological segments". That
hid the English words from the template, so they leaked into the output.
The pattern set has been fixed: the fixed words are now part of the English
pattern and only the variable word/number is a placeholder.

## What changed

- `{ord1}` now stands for the ordinal adjective only: `first`, `second`,
  …, `128th`. The words "The" and "word" are part of the English pattern
  and must be translated inside your template.
- `{seg1}` now stands for a bare number (`2`–`5`). The phrase "divided into
  … morphological segments" is part of the English pattern and must be
  translated inside your template.
- `{ref1}` still carries its parentheses, e.g. `(2:255)`.
- `{arN}` and `{termN}` are unchanged.

Example:

```
en : The {ord1} word of verse {ref1} is divided into {seg1} morphological segments.
ur : آیت {ref1} کا {ord1} لفظ {seg1} صرفی اجزاء پر مشتمل ہے۔
```

## Your job

- Source batches: `morphology/i18n/batches_redo/batch_*.jsonl`
  (485 patterns, all containing `{ord1}` and/or `{seg1}`).
- Output: `morphology/i18n/templates/<lang>_redo/batch_XXX.jsonl`, same
  `{"id","t"}` format, same ids.
- Keep your existing `morphology/i18n/ordinals/<lang>.json` and
  `morphology/i18n/glossary/<lang>.md`; update the glossary only if you
  settle a better term. Do not redo the other batches: they are valid.
- Validate each batch with:
  `python3 morphology/i18n/check_batch.py <lang> batch_XXX redo`

Translate with the same S-tier standard: faithful, natural, consistent
scholarly terminology, no ASCII double quotes, no HTML tags.
