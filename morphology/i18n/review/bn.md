# Bengali (bn) review

- Checked: all 1,588 ids against `patterns.en.jsonl`.
- Corrected: **0**. `bn.jsonl` is intentionally empty.

## Method

Every id was compared for meaning, terminology, placeholders, naturalness and
script hygiene, then re-checked with a feature-consistency pass that pairs the
English grammatical features with their Bengali markers (gender, number, case,
person, mood, tense, verb form/bāb, active/passive participle, passive voice).
No mismatch was found: the same English feature always received the same
Bengali term, and no term appeared where the English did not license it.

Placeholders: all names and counts match the English (bn may reorder them,
e.g. p0266 where `{term2}` precedes `{term1}`, which is required by the
Bengali clause order). No ASCII double quotes, no HTML, no leftover Latin
text, and every line ends with the Bengali full stop `।`.

## Terminology

The glossary (`glossary/bn.md`) is followed consistently: ইসম, নামবাচক ইসম,
ফে'ল, মাজী/মুযারে/আমরের ফে'ল, ইসমে ফায়েল, ইসমে মাফউল, মাছদার, হরফ,
মারফূ/মানসূব/মাজরূর, পুংলিঙ্গ/স্ত্রীলিঙ্গ, একবচন/দ্বিবচন/বহুবচন,
প্রথম/দ্বিতীয়/তৃতীয় পুরুষ, and the বাব numbering (চতুর্থ বাব = form IV).

## Notes for a human scholar (not errors, no change made)

- p0591: `"let"` (the lām of command) is rendered যেন; a scholar may prefer an
  explicit imperative gloss, but the current wording is defensible.
- p0100: `"while"` is rendered যখন for the circumstantial particle.
- The passive is uniformly মাজহুল and the passive participle ইসমে মাফউল,
  so the word মাজহুল only appears for passive verbs, never for participles.
