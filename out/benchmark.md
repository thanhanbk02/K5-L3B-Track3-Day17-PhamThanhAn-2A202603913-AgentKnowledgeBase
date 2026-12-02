# Benchmark results

25 questions · generator = MODEL_STRONG (`qwen2.5:7b`) · judge = same model, judge cost excluded

prices (USD per 1M tokens in / out, as recorded per row): strong 0 / 0 · fast 0 / 0

| system | accuracy | gold-page recall | latency (s) | LLM calls | tokens in / out | cost / q (USD) | errors |
|---|---|---|---|---|---|---|---|
| closed_book | 34% | 0% | 4.66 | 1.0 | 52 / 60 | 0.0000 | 0 |
| flat | 76% | 93% | 7.07 | 1.0 | 1006 / 51 | 0.0000 | 0 |
| agentic | 78% | 92% | 11.89 | 2.5 | 2345 / 103 | 0.0000 | 0 |
| wiki | 40% | 95% | 5.97 | 1.0 | 816 / 39 | 0.0000 | 0 |
| graph | 66% | 78% | 13.85 | 1.0 | 2656 / 50 | 0.0000 | 0 |
| hybrid | 68% | 98% | 10.85 | 1.0 | 2806 / 52 | 0.0000 | 0 |

## Accuracy by question type

| type | closed_book | flat | agentic | wiki | graph | hybrid |
|---|---|---|---|---|---|---|
| aggregation (n=2) | 25% | 75% | 50% | 75% | 25% | 50% |
| conflict (n=1) | 50% | 50% | 50% | 50% | 50% | 50% |
| cross_component (n=3) | 33% | 67% | 67% | 17% | 33% | 67% |
| multi_hop (n=4) | 50% | 62% | 75% | 38% | 50% | 50% |
| single_hop (n=13) | 35% | 81% | 85% | 31% | 81% | 73% |
| unanswerable (n=2) | 0% | 100% | 100% | 100% | 100% | 100% |

## One-off indexing cost

| index | LLM calls | tokens in / out | LLM time (s) | cost (USD) |
|---|---|---|---|---|
| wiki | 129 | 159947 / 22151 | 1410.3 | 0.0 |
| graph | 108 | 116344 / 47592 | 1324.9 | 0.0 |

## Per-question scores

| id | type | closed_book | flat | agentic | wiki | graph | hybrid |
|---|---|---|---|---|---|---|---|
| q01 | single_hop | 0.5 | 1.0 | 0.5 | 0.5 | 1.0 | 0.5 |
| q02 | single_hop | 0.0 | 1.0 | 1.0 | 0.5 | 1.0 | 0.5 |
| q03 | single_hop | 0.0 | 0.5 | 0.5 | 0.0 | 0.5 | 0.5 |
| q04 | single_hop | 0.5 | 1.0 | 1.0 | 0.5 | 1.0 | 1.0 |
| q05 | single_hop | 0.5 | 0.5 | 0.5 | 0.5 | 0.5 | 0.5 |
| q06 | multi_hop | 0.5 | 1.0 | 1.0 | 0.5 | 0.5 | 0.5 |
| q07 | aggregation | 0.5 | 0.5 | 0.5 | 0.5 | 0.5 | 0.5 |
| q08 | single_hop | 0.5 | 1.0 | 1.0 | 0.5 | 1.0 | 1.0 |
| q09 | cross_component | 0.5 | 1.0 | 0.5 | 0.0 | 1.0 | 1.0 |
| q10 | cross_component | 0.0 | 1.0 | 1.0 | 0.0 | 0.0 | 1.0 |
| q11 | conflict | 0.5 | 0.5 | 0.5 | 0.5 | 0.5 | 0.5 |
| q12 | single_hop | 0.5 | 0.5 | 0.5 | 0.5 | 0.5 | 0.5 |
| q13 | single_hop | 0.5 | 0.5 | 1.0 | 0.5 | 1.0 | 0.5 |
| q14 | cross_component | 0.5 | 0.0 | 0.5 | 0.5 | 0.0 | 0.0 |
| q15 | single_hop | 0.0 | 1.0 | 1.0 | 0.0 | 1.0 | 1.0 |
| q16 | single_hop | 0.5 | 1.0 | 1.0 | 0.5 | 0.5 | 1.0 |
| q17 | multi_hop | 0.5 | 0.5 | 1.0 | 0.0 | 0.5 | 0.5 |
| q18 | multi_hop | 0.5 | 0.5 | 0.5 | 0.5 | 0.5 | 0.5 |
| q19 | single_hop | 0.5 | 1.0 | 1.0 | 0.0 | 1.0 | 0.5 |
| q20 | single_hop | 0.0 | 1.0 | 1.0 | 0.0 | 1.0 | 1.0 |
| q21 | aggregation | 0.0 | 1.0 | 0.5 | 1.0 | 0.0 | 0.5 |
| q22 | single_hop | 0.5 | 0.5 | 1.0 | 0.0 | 0.5 | 1.0 |
| q23 | multi_hop | 0.5 | 0.5 | 0.5 | 0.5 | 0.5 | 0.5 |
| q24 | unanswerable | 0.0 | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 |
| q25 | unanswerable | 0.0 | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 |

Prices come from PRICE_* in .env at run time (placeholders unless you set them); indexing cost is priced when the index is built. Latency = max(wall time, recorded LLM time): cache hits replay the original call latency.
