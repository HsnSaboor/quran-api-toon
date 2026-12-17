# Russian (ru) review

- Checked: all 1,588 ids against `patterns.en.jsonl`.
- Corrected: **1** (see `ru.jsonl`).

## Method

Every id was read in full and compared with the English for meaning,
terminology, placeholders, naturalness and script hygiene. A second,
automated pass paired each English grammatical feature with its Russian
marker (род, число, падеж, лицо, наклонение, время, порода,
действительное/страдательное причастие, страдательный залог) in both
directions - a feature present in the English must appear in the Russian,
and one absent from the English must not be added.

## Correction

- p0635 «The attached possessive pronoun is third person masculine dual»
  was rendered «… в третьем лице, двойственное число», without «мужской
  род». It is now «… в третьем лице, мужской род, двойственное число»,
  matching the English and the rest of the file. (The Arabic dual pronoun
  itself is common-gender, so a scholar may prefer to correct the English
  source instead; the translation now follows the source as written.)

## Checked and accepted

- Placeholders: names and counts match exactly; `{seg1}` in p1589 is placed
  after «морфологические сегменты», which is natural Russian and allowed.
- No ASCII double quotes (only «»), no HTML, no leftover Latin text, every
  line ends with a period.
- Terminology follows `glossary/ru.md`: имя, глагол, частица, имя действия
  (масдар), действительное/страдательное причастие, слитное
  местоимение-подлежащее/-дополнение, марфу/мансуб/маджрур, юссив
  (маджзум), породы written in words (четвёртая порода), страдательный
  залог for the passive.

## Notes for a human scholar

- p0918: «by» (the oath bāʾ) is rendered «клянусь», a natural paraphrase
  rather than a literal preposition.
- The glossary's `passive voice | страдательный залог` and `passive
  participle | страдательное причастие` are kept distinct throughout.
