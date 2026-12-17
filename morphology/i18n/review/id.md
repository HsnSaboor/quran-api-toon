# Indonesian (id) review

- ids checked: 1,588 (all ids in `patterns.en.jsonl` compared against `templates/id.jsonl`)
- ids corrected: 1

## Method
Every id was compared with the English source; the file was also checked
mechanically for placeholder set/count, ASCII double quotes, HTML and empty
strings, and per-line feature correspondence (mudzakkar/muannats,
mufrad/mutsanna/jamak, marfu'/manshub/majrur/majzum, madhi/mudhari', majhul,
isim fa'il/maf'ul, amr, wazan I-XII, nakirah, mutakallim/mukhathab/ghaib).
All feature checks passed.

## Issue categories
- Leftover English (1): p0137 quoted the English auxiliaries “is”, “are”, “do”
  instead of their Indonesian equivalent. Every other quoted item in the file is
  localized, so it was corrected to “apakah”.

## Notes
- Terminology is consistent and follows the Indonesian glossary (isim, fi'il,
  huruf, madhi/mudhari', marfu'/manshub/majrur/majzum, majhul, isim fa'il/maf'ul,
  mashdar, zharaf zaman/makan, huruf mashdariyah, huruf muqatha'ah).
- No concern needing a human scholar.
