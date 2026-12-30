from matching import match


def test_duplicate_masks_and_merged_objects() -> None:
    a, b = {1, 2}, {3, 4}
    assert match([a, b], [a, a]) == (1, 1, 1)
    assert match([a, b], [a | b]) == (1, 0, 1)
    # A greedy first match would leave the second prediction unmatched.
    assert match([a, b], [a | b, a]) == (2, 0, 0)
    assert match([a, b], []) == (0, 0, 2)
