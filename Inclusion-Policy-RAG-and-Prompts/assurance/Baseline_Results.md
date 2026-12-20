# Retrieval baseline — Inclusion-and-Accessibility-Policy

Source pin: `45dda545e3f3faca9dcd3eb3ec4189c4da829f6d`. 6 selected sources, 130 chunks in 1 compressed JSONL shard(s); 0 soft-target oversize chunks retained intact, 6 sources lack YAML frontmatter. See manifest for source-by-source metadata gaps. All remain review-only.

V1 development measured top-five chunk-hit floor: 16/28. V2 uses separate mandatory evidence groups. V1 and v2 use the same questions, not independently sampled evaluations.

## Development

| Engine | Any hit@5 | Recall@5 | Complete@5 | MRR@10 | Paired complete@5 |
| --- | ---: | ---: | ---: | ---: | ---: |
| bm25 | 57.1% | 57.1% | 57.1% | 0.470 | 28.6% |
| fielded_lexical | 57.1% | 57.1% | 57.1% | 0.521 | 35.7% |
| lexical_fusion | 53.6% | 53.6% | 53.6% | 0.503 | 21.4% |

28 evidence-bearing and two unavailable cases; explicit answer decisions: zero.

## Challenge

| Engine | Any hit@5 | Recall@5 | Complete@5 | MRR@10 | Paired complete@5 |
| --- | ---: | ---: | ---: | ---: | ---: |
| bm25 | 37.5% | 25.0% | 12.5% | 0.439 | 0.0% |
| fielded_lexical | 75.0% | 43.8% | 12.5% | 0.494 | 0.0% |
| lexical_fusion | 62.5% | 37.5% | 12.5% | 0.425 | 0.0% |

8 evidence-bearing and two unavailable cases; explicit answer decisions: zero.

Observed floors are regression diagnostics, not targets or release criteria. The public challenge set is small. Complete evidence scores reflect initial, incomplete judgements; unjudged passages may be relevant. No model inference, answer generation, actual abstention, runtime permissions, conformance or participant outcomes evaluated. Run python eval_v2.py --json /tmp/rag-eval.json for full per-case rankings and slices.

Environment: Python 3.12 and PyYAML 6.0.3. Existing repository tests run independently; only synthetic fixtures and local preview/export checks, no real publication.
