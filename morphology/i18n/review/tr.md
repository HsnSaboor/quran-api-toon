# Turkish (tr) review

- ids checked: 1,588 (all ids in `patterns.en.jsonl` compared against `templates/tr.jsonl`)
- ids corrected: 1

## Method
Every id was compared with the English source; the file was also checked
mechanically for placeholder set/count, ASCII double quotes, HTML and empty
strings, and for per-line feature correspondence (müzekker/müennes,
müfred/tesniye/cemî, merfû/mansûb/mecrûr/meczûm, mâzî/muzârî, meçhûl,
ism-i fâil/mef'ûl, emir, bâb I-XII, nekre, mütekellim/muhatap/gâib) and for the
verse/chapter numbers in the reference lines.

## Issue categories
- Missing qualifier (1): p0635 renders «third person masculine dual» as
  «gâib tesniyedir», dropping «müzekker». The same file writes
  «müzekker tesniye» in all comparable lines; corrected to
  «gâib müzekker tesniyedir».

## Notes
- The bâb names are consistent and correct: II tef'îl, III mufâale, IV if'âl,
  V tefe''ül, VI tefâül, VII infiâl, VIII iftiâl, IX if'ilâl, X istif'âl,
  XI on birinci bâb, XII on ikinci bâb.
- Turkish quotation marks (“ ”) and punctuation are used; all placeholders are
  intact.
- No concern needing a human scholar.
