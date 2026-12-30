# Mask R-CNN, SAM 2 and a counting problem

Mask R-CNN labelled a microscopy image as an umbrella. The model knew everyday categories, and a nucleus was never an option. SAM 2 produced **70 masks** on the same image. How many of those actually corresponded to nuclei?

| Image in the original comparison | What happened |
| --- | --- |
| Coins | 24 visible coins, 28 SAM 2 proposals |
| Retina | Neither approach traced the vessels in this example |
| Nuclei | Faint and touching nuclei were difficult to separate |

## Which masks made it into the comparison?

We used the COCO weights for `maskrcnn_resnet50_fpn_v2` and a detection score threshold of 0.2 for these three images. SAM 2 ran in automatic mode. To make the overlays readable, we retained proposals covering more than 0.05% and less than 60% of the image. We displayed up to 80 on the nuclei image and 40 on the others. The counts above refer to that configuration.

The lab paired each Mask R-CNN instance with its highest-overlap SAM 2 mask. That measures how often the two models agree. It cannot tell us whether either one traced the right biological structure. On the retinal image, the filtered list was empty.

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

The [regression test](test_matching.py) also checks an ordering trap. Suppose the merged proposal arrives first and claims A. A later proposal covers only A. A greedy assignment would stop at one match. Reassigning the merged proposal to B makes room for the second proposal and yields two matches. Even then, one boundary is poor. I would report overlap quality alongside the match count.

This is a follow-up evaluation exercise on synthetic masks. The lab observations above are qualitative. I’d need independent instance annotations to measure how many nuclei were missed. The script runs with Python 3.11+ and needs no images or model checkpoints.

[Mask R-CNN paper](https://arxiv.org/abs/1703.06870) · [SAM 2 paper](https://arxiv.org/abs/2408.00714)
