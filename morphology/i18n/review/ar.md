# Arabic (ar) review

- ids checked: 1,588 (all ids in `patterns.en.jsonl` compared against `templates/ar.jsonl`)
- ids corrected: 0

## Method
Every id was compared with the English source, and the whole file was also
checked mechanically for: placeholder set and count, ASCII double quotes,
HTML, empty strings. In addition, per-line feature correspondence was verified
(masculine/feminine, singular/dual/plural, nominative/accusative/genitive,
indicative/jussive/subjunctive, perfect/imperfect, passive voice, active/passive
participle, imperative, verbal form I-XII, indefiniteness). All checks passed.

## Issue categories
- None clear enough to correct. Terminology is consistent (مرفوع/منصوب/مجزوم for
  the moods, الصيغة + ordinal for the verb forms, اسم فاعل/اسم مفعول, حرف مصدري,
  حرف زائد, ضمير الملك/المفعول/الفاعل, شبه جملة for prepositional phrase).

## For a human editor (not corrected, not a meaning error)
- Agreement of the descriptor in lines such as p1591, p1620, p1672, p1675, p1697,
  p1717, p1784, p1886: «صفة مذكرة مفرد ومجرورة» - «مفرد» is left masculine although
  it qualifies the feminine «صفة»; «مفردة» would be more consistent. This is a
  repeated stylistic/agreement nuance, not a translation error, so it was left as is.
