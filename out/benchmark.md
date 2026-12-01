# Benchmark results

25 questions · generator = MODEL_STRONG (`gpt-5.4`) · judge = same model, judge cost excluded

prices (USD per 1M tokens in / out, as recorded per row): strong 2.5 / 15 · fast 0.75 / 4.5

| system | accuracy | gold-page recall | latency (s) | LLM calls | tokens in / out | cost / q (USD) | errors |
|---|---|---|---|---|---|---|---|
| closed_book | 48% | 0% | 2.52 | 1.0 | 51 / 81 | 0.0013 | 0 |
| flat | 94% | 93% | 2.31 | 1.0 | 999 / 91 | 0.0039 | 0 |
| agentic | 94% | 92% | 3.41 | 2.1 | 1582 / 124 | 0.0040 | 0 |
| wiki | 62% | 98% | 2.02 | 1.0 | 2174 / 86 | 0.0067 | 0 |
| graph | 86% | 85% | 2.11 | 1.0 | 2556 / 83 | 0.0076 | 0 |
| hybrid | 94% | 98% | 2.15 | 1.0 | 2668 / 94 | 0.0081 | 0 |

## Accuracy by question type

| type | closed_book | flat | agentic | wiki | graph | hybrid |
|---|---|---|---|---|---|---|
| aggregation (n=2) | 25% | 75% | 75% | 0% | 50% | 75% |
| conflict (n=1) | 50% | 50% | 50% | 100% | 100% | 100% |
| cross_component (n=3) | 83% | 100% | 100% | 17% | 67% | 100% |
| multi_hop (n=4) | 88% | 100% | 100% | 62% | 75% | 88% |
| single_hop (n=13) | 31% | 96% | 96% | 73% | 96% | 96% |
| unanswerable (n=2) | 50% | 100% | 100% | 100% | 100% | 100% |

## One-off indexing cost

| index | LLM calls | tokens in / out | LLM time (s) | cost (USD) |
|---|---|---|---|---|
| wiki | 132 | 196754 / 76248 | 742.9 | 1.0862 |
| graph | 110 | 137885 / 57841 | 610.4 | 1.2123 |

## Per-question scores

| id | type | closed_book | flat | agentic | wiki | graph | hybrid |
|---|---|---|---|---|---|---|---|
| q01 | single_hop | 0.0 | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 |
| q02 | single_hop | 0.5 | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 |
| q03 | single_hop | 0.5 | 1.0 | 1.0 | 1.0 | 0.5 | 0.5 |
| q04 | single_hop | 0.5 | 1.0 | 1.0 | 0.0 | 1.0 | 1.0 |
| q05 | single_hop | 0.5 | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 |
| q06 | multi_hop | 1.0 | 1.0 | 1.0 | 0.0 | 1.0 | 1.0 |
| q07 | aggregation | 0.5 | 0.5 | 0.5 | 0.0 | 0.0 | 0.5 |
| q08 | single_hop | 0.5 | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 |
| q09 | cross_component | 0.5 | 1.0 | 1.0 | 0.0 | 1.0 | 1.0 |
| q10 | cross_component | 1.0 | 1.0 | 1.0 | 0.0 | 1.0 | 1.0 |
| q11 | conflict | 0.5 | 0.5 | 0.5 | 1.0 | 1.0 | 1.0 |
| q12 | single_hop | 0.5 | 1.0 | 1.0 | 0.5 | 1.0 | 1.0 |
| q13 | single_hop | 0.0 | 0.5 | 1.0 | 1.0 | 1.0 | 1.0 |
| q14 | cross_component | 1.0 | 1.0 | 1.0 | 0.5 | 0.0 | 1.0 |
| q15 | single_hop | 0.0 | 1.0 | 1.0 | 0.5 | 1.0 | 1.0 |
| q16 | single_hop | 0.0 | 1.0 | 1.0 | 0.5 | 1.0 | 1.0 |
| q17 | multi_hop | 1.0 | 1.0 | 1.0 | 1.0 | 0.5 | 1.0 |
| q18 | multi_hop | 1.0 | 1.0 | 1.0 | 1.0 | 0.5 | 0.5 |
| q19 | single_hop | 0.5 | 1.0 | 0.5 | 0.5 | 1.0 | 1.0 |
| q20 | single_hop | 0.0 | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 |
| q21 | aggregation | 0.0 | 1.0 | 1.0 | 0.0 | 1.0 | 1.0 |
| q22 | single_hop | 0.5 | 1.0 | 1.0 | 0.5 | 1.0 | 1.0 |
| q23 | multi_hop | 0.5 | 1.0 | 1.0 | 0.5 | 1.0 | 1.0 |
| q24 | unanswerable | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 |
| q25 | unanswerable | 0.0 | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 |

Prices come from PRICE_* in .env at run time (placeholders unless you set them); indexing cost is priced when the index is built. Latency = max(wall time, recorded LLM time): cache hits replay the original call latency.
