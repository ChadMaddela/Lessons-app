# Phase 7: qwen3.5:4b vs qwen3.5:9b (2026-12-28)

Same tasks, fixed seeds, open or fake material only. Script: `scripts/phase7_compare.py`; raw replies in
`dev-data/phase7/compare.json`. PC: RTX 5050 Laptop GPU (8 GB), 16 GB RAM, Ollama 0.40.26, cloud off.

| | qwen3.5:4b | qwen3.5:9b |
|---|---|---|
| First call (load), s | 7.0 | 11.9 |
| Runs on | 100% GPU, 3.2 GB | 87% GPU, 6.0 GB |
| Median call, s | 1.4 | 3.0 |
| Tokens per second | 62.3 | 34.5 |
| Rewordings accepted by the code checker | 10/15 | 6/15 |
| Well-formed questions (4 different choices, key in range, no calculation) | 19/20 | 19/20 |
| Seconds per 5 questions | 11.7 | 23.1 |

Rewording: both keep numbers right. Rejections are the checker being strict: "horizontal" added, "left end"
dropped, the weight rule reworded. Both models failed every beam rewording; the original text is then used.

Conceptual questions: spot check of 10 keys per model (lessons 5.02 and 6.02; a first impression only, Chad's
ratings decide). 4B marked a wrong choice as the key in about 7 of 10 (for example "a scale reads your mass in
kilograms", "draw only contact forces"). 9B was wrong in about 3 of 10 (for example "a rope pulling a sled" as a
field force). Every key stays a draft until Chad approves it.

Recommendation: 4B for rewording (fast; code rejects any change). 9B for conceptual questions: it is fast enough
for daytime use on this GPU (about 23 s per 5 questions), so it need not wait for overnight jobs.
