# Mask R-CNN, SAM 2 and a counting problem

Mask R-CNN labelled a microscopy image as an umbrella. The model knew everyday categories, and a nucleus was never an option. SAM 2 produced **70 masks** on the same image. How many of those actually corresponded to nuclei?

| Image in the original comparison | What happened |
| --- | --- |
| Coins | 24 visible coins, 28 SAM 2 proposals |
| Retina | Neither approach traced the vessels in this example |
| Nuclei | Faint and touching nuclei were difficult to separate |

## Why matching matters

Imagine three objects, A, B and C. Two sets of predictions have the right total. Only one finds all three objects.

| Predictions | Matched | Extra | Missed |
| --- | ---: | ---: | ---: |
| A, B, C | 3 | 0 | 0 |
| A, A, C | 2 | 1 | 1 |
| A∪B, C | 2 | 0 | 1 |

```sh
python3 matching.py
```

[matching.py](matching.py) treats each mask as a set of pixel indices. A proposal can match a reference if their intersection over union is at least 0.5. An augmenting path can move an earlier assignment to make room for a later one. Each reference and proposal can be used once.

The last row shows a limitation of that threshold: a merged mask covering two equal objects qualifies for either one. Raise the threshold above 0.5 and it matches neither.

This is a follow-up evaluation exercise on synthetic masks. The lab observations above are qualitative. I’d need independent instance annotations to measure how many nuclei were missed. The script runs with Python 3.11+ and needs no images or model checkpoints.

[Mask R-CNN paper](https://arxiv.org/abs/1703.06870) · [SAM 2 paper](https://arxiv.org/abs/2408.00714)
