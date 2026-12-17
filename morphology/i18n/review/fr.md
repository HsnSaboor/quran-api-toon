# French (fr) review

- ids checked: 1,588 (all ids in `patterns.en.jsonl` compared against `templates/fr.jsonl`)
- ids corrected: 3

## Method
Every id was compared with the English source; the file was also checked
mechanically for placeholder set/count, ASCII double quotes, HTML and empty
strings, and for per-line feature correspondence (masculin/féminin,
singulier/duel/pluriel, nominatif/accusatif/génitif,
indicatif/jussif/subjonctif, accompli/inaccompli, passif, participe actif/passif,
impératif, forme I-XII, indéterminé, première/deuxième/troisième personne) and
for the verse/chapter numbers in the reference lines.

## Issue categories
- Missing qualifier (3): p0284, p0635, p1269 render «third person masculine
  dual» as «troisième personne du duel», dropping «masculin». Every other dual
  line in the file says «duel masculin», so this is an inconsistency rather than
  a stylistic choice; corrected to «duel masculin».

## Notes
- Terminology is consistent (accompli/inaccompli, marfūʿ/manṣūb/majrūr/jussif,
  participe actif/passif, particule de l'apodose, harf-i cer…), French guillemets
  are used throughout, and all placeholders are intact.
- No concern needing a human scholar.
