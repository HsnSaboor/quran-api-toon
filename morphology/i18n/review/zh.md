# Chinese (zh) review

- ids checked: 1,588 (all ids in `patterns.en.jsonl` compared against `templates/zh.jsonl`)
- ids corrected: 1

## Method
Every id was compared with the English source; the file was also checked
mechanically for placeholder set/count, ASCII double quotes, HTML and empty
strings, full-width punctuation (（）、，。「」) and a closing 。, and for per-line
feature correspondence (阳性/阴性, 单数/双数/复数, 主格/宾格/属格,
陈述式/虚拟式/切格, 过去式/现在式, 被动, 主动分词/被动分词, 命令式, 第 N 式,
泛指, 第一/第二/第三人称). The chapter and verse numbers of every {ref1} line
were verified, and the English↔Chinese mapping was checked for collisions: the
1,588 English templates map one-to-one onto 1,588 distinct Chinese templates.

## Issue categories
- Particle gloss (1): p0003. The prefixed preposition here is bi, glossed
  「与」, which is comitative (in the company of). bi is instrumental, so the
  line now reads 「以」或「凭」. p0918 (bi of the oath) already used 「以」, and
  p0835, the one place where the Arabic is genuinely comitative, keeps 「与」.

## Notes for an editor (not corrected)
- p0137 renders the English auxiliaries is/are/do as 「是」「为」或「吗」; the
  是/为 pair is redundant and 吗 is a question marker rather than a rendering of
  do. Understandable, but a scholar may want to settle the wording.
- Terminology is consistent and follows the glossary (虚词 for particle,
  主格/宾格/属格, 陈述式/虚拟式/切格, 过去式/现在式/命令式,
  主动分词/被动分词, 动名词, 接尾代词, 第 N 式). One choice worth confirming:
  a particle of interpretation is rendered 名词化虚词 (p1072, p1188, p1743)
  while an explanation particle is 解释虚词.
- No other concern needing a human scholar.
