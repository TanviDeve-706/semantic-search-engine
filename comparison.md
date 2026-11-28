# Keyword Search vs. Semantic Search — Comparison

Same 5 queries run through both engines (40-entry thriller/detective movie dataset).

## Query 1: "detective hunts a serial killer through cryptic clues"

- **Semantic top results:** The Bone Collector (~0.55), Zodiac (~0.52), The Usual Suspects (~0.48)
- **Keyword top results:** The Bone Collector (score 5), Along Came a Spider (score 3), Zodiac (score 3)
- **Verdict:** Both work — the query shares literal words with the dataset.

## Query 2: "someone is wrongly accused and must clear their name"

- **Semantic top results:** The Fugitive (~0.50), Who Framed Roger Rabbit (~0.46), Gone Girl (~0.45)
- **Keyword top results:** Gone Girl (score 3, only "is"), everything else **score 0**
- **Verdict:** Semantic search nails the *meaning* (wrongful accusation) even though none of the matched entries contain the words "wrongly", "accused", or "clear". Keyword search has zero signal beyond a stopword.

## Query 3: "disappearance inside a rich family investigated years later"

- **Semantic top results:** The Girl with the Dragon Tattoo (~0.55), Gone Girl (~0.46), Mystic River (~0.42)
- **Keyword top results:** **All scores 0** — none of "disappearance", "rich", "family", "years", "later" appear in the top matches' texts verbatim ("wealthy" vs "rich", "decades-old" vs "years later").
- **Verdict:** Complete keyword failure. Semantic search bridges the vocabulary gap.

## Query 4: "man loses his memory and tries to solve his wife's murder"

- **Semantic top results:** Memento (~0.62), Insomnia (~0.40), Shutter Island (~0.38)
- **Keyword top results:** Memento (score 3), The Fugitive (score 3, via "wife" + "murder"), Oldboy (score 2)
- **Verdict:** Both find Memento, but only semantic search ranks it first and understands the memory-loss aspect; keyword ranking is accidental word overlap.

## Query 5: "mind games that make someone question their own reality"

- **Semantic top results:** The Game (~0.50), Shutter Island (~0.48), The Machinist (~0.43)
- **Keyword top results:** **All scores 0** — "mind games", "question", "reality" appear in none of the matched texts.
- **Verdict:** The clearest win for semantic search: abstract concepts ("questioning reality") have no literal keywords to match.

## Summary

| Query | Keyword works? | Semantic finds correct result? |
| --- | --- | --- |
| 1 | Yes | Yes |
| 2 | Mostly no (1 weak hit) | Yes |
| 3 | No | Yes |
| 4 | Yes, but imprecise | Yes, correctly ranked |
| 5 | No | Yes |

Keyword search only matches literal word overlap, so it fails on paraphrases,
synonyms, and abstract concepts. Semantic search matches *meaning*, making it
robust to vocabulary differences — exactly what the Week 2 task demonstrates.