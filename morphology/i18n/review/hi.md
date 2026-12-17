# Hindi (hi) review

- Checked: all 1,588 ids against `patterns.en.jsonl`.
- Corrected: **1** (see `hi.jsonl`).

## Method

Every id was read against the English, then re-checked with an automated
feature-consistency pass pairing English grammatical features with their
Hindi markers (लिंग, वचन, इराब, पुरुष, हालत, माज़ी/मुज़ारे/अम्र, बाब,
इस्म-ए-फ़ाइल/मफ़ऊल, मजहूल) in both directions, plus a check that each
English term is always rendered by the same Hindi term.

## Correction

- p0635 «The attached possessive pronoun is third person masculine dual»
  was rendered «मुत्तसिल ज़मीर-ए-मिल्कियत ग़ाइब तसनिया है।», without
  «मुज़क्कर». It is now «… ग़ाइब मुज़क्कर तसनिया है।», as the English
  states and as the file does for every other masculine-dual line. (The
  Arabic dual pronoun is common-gender in form, so a scholar may prefer to
  amend the English source instead.)

## Checked and accepted

- Placeholders: names and counts match exactly; word order follows the
  English. {seg1} in p1589 is placed before «रूपिम खंडों», which is natural.
- No ASCII double quotes (only “ ”), no HTML, no leftover Latin text, every
  line ends with the Hindi danda `।`.
- Terminology follows `glossary/hi.md` consistently: संज्ञा, इस्म-ए-ख़ास,
  नकरा, क्रिया, माज़ी/मुज़ारे/अम्र, इस्म-ए-फ़ाइल, इस्म-ए-मफ़ऊल, मसदर,
  हर्फ़-ए-जर, हर्फ़-ए-अत्फ़, मरफ़ू/मन्सूब/मजरूर/मजज़ूम, and बाब numbering
  (चौथा बाब = form IV). The passive is uniformly मजहूल.

## Notes for a human scholar

- हर्फ़-ए-माने’ (preventive particle) uses an apostrophe for ع; it is
  consistent across all its occurrences.
- p0137: the English glosses «is», «are», «do» are collapsed to «क्या»,
  which is idiomatic for the interrogative particle but loses the
  three-way illustration.
- p0591: «let» is rendered «चाहिए»; defensible, but a scholar may prefer
  «करने दो» / «चाहिए कि».
