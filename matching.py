"""Score instance masks by maximum-cardinality one-to-one matching."""

from collections.abc import Sequence
from typing import NamedTuple


class Counts(NamedTuple):
    hits: int
    extra: int
    missed: int


def match(
    truth: Sequence[set[int]], proposals: Sequence[set[int]], threshold: float = 0.5
) -> Counts:
    """Each nonempty mask is a set of flattened pixel indices."""
    if not 0 < threshold <= 1 or any(not mask for mask in (*truth, *proposals)):
        raise ValueError("Use nonempty masks and an IoU threshold in (0, 1].")
    candidates = [
        [
            j
            for j, target in enumerate(truth)
            if len(mask & target) / len(mask | target) >= threshold
        ]
        for mask in proposals
    ]
    owner: dict[int, int] = {}

    def assign(proposal: int, seen: set[int]) -> bool:
        """Try to reassign an earlier match before giving up on a proposal."""
        for target in candidates[proposal]:
            if target in seen:
                continue
            seen.add(target)
            if target not in owner or assign(owner[target], seen):
                owner[target] = proposal
                return True
        return False

    hits = sum(assign(i, set()) for i in range(len(proposals)))
    return Counts(hits, len(proposals) - hits, len(truth) - hits)


if __name__ == "__main__":
    a, b, c = {0, 1, 2}, {3, 4, 5}, {8, 9}
    for proposals in ([a, b, c], [a, a, c], [a | b, c]):
        print(f"{len(proposals)} proposals: {match([a, b, c], proposals)}")
