import pytest
from utils import deduplicate, chunk

def test_deduplicate():
    # Test with integers
    assert deduplicate([1, 2, 2, 3]) == [1, 2, 3]
    # Test with strings
    assert deduplicate(["a", "b", "a"]) == ["a", "b"]
    # Test empty sequence
    assert deduplicate([]) == []
    # Test maintaining order
    assert deduplicate([5, 1, 2, 5, 3, 1]) == [5, 1, 2, 3]

def test_chunk():
    # Test with a list
    assert list(chunk([1, 2, 3, 4, 5], 2)) == [[1, 2], [3, 4], [5]]
    # Test with a tuple
    assert list(chunk((1, 2, 3, 4, 5), 2)) == [[1, 2], [3, 4], [5]]
    # Test with a generator
    gen = (x for x in [1, 2, 3, 4, 5])
    assert list(chunk(gen, 2)) == [[1, 2], [3, 4], [5]]
    # Test chunk size exactly equal to sequence length
    assert list(chunk([1, 2, 3], 3)) == [[1, 2, 3]]
    # Test chunk size larger than sequence length
    assert list(chunk([1, 2], 5)) == [[1, 2]]
    # Test empty sequence
    assert list(chunk([], 2)) == []
    # Test types of yielded chunks
    for c in chunk([1, 2, 3, 4], 2):
        assert isinstance(c, list)
    for c in chunk((1, 2, 3, 4), 2):
        assert isinstance(c, list)
