# Independent review brief

You are reviewing machine-assisted but human-standard translations of a
scholarly Quran-morphology dataset. Be a careful, conservative editor.

Working directory: `/home/saboor/code/quran-api-toon`

## Inputs

- English source: `morphology/i18n/patterns.en.jsonl` (1,588 lines:
  `{"id","n","en"}`). `{ord1}`, `{seg1}`, `{ref1}`, `{arN}`, `{termN}` are
  placeholders; `{arN}` is filled with an Arabic term, `{termN}` with a
  Latin transliteration, `{ref1}` with a verse reference, `{seg1}` with a
  number and `{ord1}` with an ordinal adjective.
- Translation: `morphology/i18n/templates/<lang>.jsonl` (`{"id","t"}`).

## What to check, per id

1. Meaning: every clause of the English is present, none added, none
   reversed (e.g. subject/object, active/passive, singular/plural).
2. Terminology: the target language's established Arabic-grammar term is
   used, consistently.
3. Placeholders: kept exactly (same names, same count), placed where the
   target grammar wants them; nothing inside them translated.
4. Naturalness: not translationese, correct agreement, correct script
   punctuation, native quotation marks (never ASCII `"`).
5. No leftover English words and no HTML.

## Output

For each assigned language:

- `morphology/i18n/review/<lang>.jsonl` - one `{"id": "...", "t": "<corrected template>"}`
  per line, **only for ids with a clear error**. If a line is acceptable,
  leave it out.
- `morphology/i18n/review/<lang>.md` - a short summary: how many ids you
  checked, how many you corrected, the issue categories, and any concern
  that needs a human scholar.

Rules:

- Be conservative. Fix clear errors (wrong meaning, missing clause, wrong
  term, untranslatable placeholder position); do not rewrite for taste.
- Keep the same placeholders in every corrected line and never use ASCII
  double quotes.
- Process one language at a time and write its files before moving on.
- Do not modify `templates/`, `batches/`, `build.py`, `check_batch.py`, the
  English source or another language's files.
- Work until every assigned language has both files.
