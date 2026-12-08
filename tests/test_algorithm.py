import random

import pytest

from algorithms.fibonacci import fibonacci, fibonacci_recursive
from algorithms.climbing_stairs import climbing_stairs
from algorithms.gcd import gcd
from algorithms.fast_pow import fast_pow
from algorithms.nested_traversal import traverse_nested
from algorithms.bubble_sort import bubble_sort
from algorithms.merge_sort import merge_sort
from algorithms.stack import Stack
from algorithms.generators.random_array import random_array
from algorithms.generators.sorted_array import sorted_array
from algorithms.generators.reverse_sorted_array import reverse_sorted_array
from algorithms.generators.nearly_sorted_array import nearly_sorted_array
from algorithms.generators.duplicate_array import array_with_duplicates


SORTS = [bubble_sort, merge_sort]


def test_recursive_algorithms():
    assert fibonacci(0) == 0
    assert fibonacci(1) == 1
    assert fibonacci_recursive(10) == 55
    assert climbing_stairs(0) == 1
    assert climbing_stairs(5) == 8
    assert gcd(-48, 18) == 6
    assert fast_pow(2, 10) == 1024
    assert list(traverse_nested([1, [2, {"name": 3}], 4])) == [1, 2, "name", 3, 4]


@pytest.mark.parametrize("sort", SORTS)
def test_sorting_edge_cases(sort):
    assert sort([]) == []
    assert sort([1]) == [1]
    assert sort([3, 1, 2, 1, -1]) == [-1, 1, 1, 2, 3]
    assert sort([3, 3, 1, 3]) == [1, 3, 3, 3]


@pytest.mark.parametrize("sort", SORTS)
def test_sorting_does_not_change_input(sort):
    values = [3, 1, 2]
    sort(values)
    assert values == [3, 1, 2]


def test_sorting_result_is_reproducible():
    rng = random.Random(100)
    values = [rng.randint(-100, 100) for _ in range(200)]
    expected = sorted(values)
    for sort in SORTS:
        assert sort(values) == expected


@pytest.mark.parametrize("size", [0, 1, 20])
@pytest.mark.parametrize("generator", [
    random_array,
    sorted_array,
    reverse_sorted_array,
    nearly_sorted_array,
    array_with_duplicates,
])
def test_generators(generator, size):
    if generator == sorted_array:
        values = generator(size)
    else:
        values = generator(size, seed=42)

    assert len(values) == size
    assert all(isinstance(value, int) for value in values)


def test_stack():
    stack = Stack()
    assert not stack

    with pytest.raises(IndexError):
        stack.pop()
    with pytest.raises(IndexError):
        stack.peek()

    stack.push(1)
    stack.push(2)
    assert stack.peek() == 2
    assert len(stack) == 2
    assert stack.pop() == 2
    assert stack.pop() == 1
