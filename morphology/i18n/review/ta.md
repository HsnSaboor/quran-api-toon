# Tamil (ta) review

- Checked: all 1,588 ids against `patterns.en.jsonl`.
- Corrected: **10** (listed in `ta.jsonl`).

## Method

Every id was read against the English, then re-checked with a
feature-consistency pass pairing English grammatical features with their
Tamil markers (பால், எண், காரகம், நபர், மன்ஸூப்/முழாரிஉ/மஜ்ஸூம், காலம்,
சீகா, இஸ்மு ஃபாஇல்/மஃபூஉல், செயப்பாட்டு) in both directions: a feature in
the English must be present in the Tamil, and a feature absent from the
English must not be added.

## Corrections

Added gender (`ஆண்பால்`) that the English does not state - the Arabic dual
forms involved are common-gender, and the rest of the file renders
"second/third person dual" without gender (cf. p0553, p1078, p1080, p1186,
p1233):

- p0906, p1079, p1524

Misspelling of the standard term பெயர்ச்சொல் as பெயர்சொல் (the file uses
பெயர்ச்சொல் 226 times):

- p1305, p1481, p1554, p2067, p2072 (சிறப்புப் பெயர்ச்சொல்)
- p0903, p0905 (நிபந்தனைப் பெயர்ச்சொல்)

## Checked and accepted

- Placeholders: names and counts all match; order follows the English.
- Quotation marks: only “ ” appear, never ASCII `"`. No HTML, no leftover
  Latin text, every line is non-empty and ends with a full stop.
- Terminology follows `glossary/ta.md`: இஸ்மு ஃபாஇல், இஸ்மு மஃபூஉல்,
  மஸ்தர், முன்னிடைச் சொல், இடைச்சொல், மர்ஃபூஉ/மன்ஸூப்/மஜ்ரூர்,
  முழாரிஉ/மன்ஸூப்/மஜ்ஸூம், and the சீகா numbering (நான்காம் சீகா = form IV).
- Chapter/verse numbers were verified separately for all 30 "Verse N of
  chapter M" lines.

## Notes for a human scholar

- The glossary's `passive (voice) | செயப்பாட்டு` is used consistently, and
  மஜ்ஸூம் only for the jussive, so no confusion arises between the
  accusative case/particle and the subjunctive, which share மன்ஸூப். A
  scholar may want to disambiguate those two uses in the glossary.
