# Urdu (ur) review

- ids checked: 1,588 (all ids in `patterns.en.jsonl` compared against `templates/ur.jsonl`)
- ids corrected: 0

## Method
Every id was compared with the English source; the file was also checked
mechanically for placeholder set/count, ASCII double quotes, HTML and empty
strings, and the mapping of the Arabic verb-form names was verified for every
form (II تَفْعِیل, III مُفاعَلَۃ, IV اِفعال, V تَفَعُّل, VI تَفاعُل, VII اِنْفِعال,
VIII اِفْتِعال, IX اِفْعِلال, X اِسْتِفْعال, XI گیارہویں باب, XII بارہویں باب).

## Issue categories
- None clear enough to correct. Termination is consistent (مذکر/مؤنث, واحد/تثنیہ/جمع,
  حاضر/غائب and حاضرہ/غائبہ, مرفوع/منصوب/مجرور/مجزوم, مجہول for the passive),
  terminology follows the Urdu glossary (حرف جار, حرف عطف, اسم موصول, ضمیر متصل ملکیت,
  حروف مقطعات), placeholders are in place, and Urdu punctuation (۔ ، ” “) is used.

## Notes for an editor (not corrected)
- p0266/p0615 keep the correct placeholder order ({term2} کی بجائے {term1} = "{term1}
  instead of {term2}"), which is easy to misread but is right.
- «حاضرہ»/«غائبہ» for feminine second/third person is used consistently and matches
  common Urdu grammar usage; no change made.
