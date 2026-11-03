"""
Elementary Algorithms: Sorting and Searching Reference Implementations.

Module: 00-prerequisites/elementary-algorithms/python/sorting_and_searching.py
Stage: 00-prerequisites

Contains complete, type-annotated implementations of foundational sorting,
searching, and selection algorithms using exclusively the Python 3 standard library:
- binary_search: Classic exact-match binary search and monotone predicate boundary search.
- find_peak: Unimodal array peak finding in O(log n) time.
- merge_sort: Stable divide-and-conquer comparative sorting with guaranteed O(n log n).
- quicksort: In-place randomized quicksort with Hoare/Lomuto partitioning.
- heapsort: In-place comparative sorting using Floyd's O(n) heapify and sift-down.
- counting_sort: Stable non-comparative sorting for bounded integer keys in O(n + K).
- radix_sort_lsd: Multi-digit non-comparative sorting using stable counting sort passes.
- bucket_sort: Non-comparative sorting for uniformly distributed floats in [0, 1).
- streaming_top_k: Online top-k element selection over streams using an O(k) min-heap.
"""

from __future__ import annotations

import heapq
import random
from typing import Callable, Iterable, List, Optional, Sequence, TypeVar

T = TypeVar("T")


# =============================================================================
# 1. Binary Search on Sorted Arrays & Monotone Predicates
# =============================================================================


def binary_search(arr: Sequence[T], target: T) -> int:
    """
    Search for target in sorted sequence arr.
    Returns:
        Index of target if found; -1 if not present.
    Time: O(log n), Space: O(1).
    """
    left = 0
    right = len(arr) - 1

    while left <= right:
        mid = left + (right - left) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return -1


def binary_search_predicate(
    low: int, high: int, predicate: Callable[[int], bool]
) -> int:
    """
    Find the smallest integer x in [low, high] such that predicate(x) is True.
    Assumes predicate is monotonically non-decreasing:
        predicate(x) == False for all x < ans, and
        predicate(x) == True for all x >= ans.
    If predicate is False for all x in [low, high], returns high + 1.
    Time: O(log(high - low)), Space: O(1).
    """
    left = low
    right = high
    ans = high + 1

    while left <= right:
        mid = left + (right - left) // 2
        if predicate(mid):
            ans = mid
            right = mid - 1  # Try to find a smaller index satisfying the predicate
        else:
            left = mid + 1

    return ans


def find_peak(arr: Sequence[int]) -> int:
    """
    Find a peak element index in an array where arr[i] >= arr[i-1] and arr[i] >= arr[i+1].
    (Elements outside array bounds are treated as -infinity).
    Guaranteed to find at least one local peak in any array in O(log n) time.
    Time: O(log n), Space: O(1).
    """
    n = len(arr)
    if n == 0:
        raise ValueError("Cannot find peak in empty array.")
    if n == 1:
        return 0

    left = 0
    right = n - 1

    while left < right:
        mid = left + (right - left) // 2
        # If the slope is increasing towards mid + 1, a peak must lie in [mid + 1, right]
        if arr[mid] < arr[mid + 1]:
            left = mid + 1
        else:
            right = mid

    return left


# =============================================================================
# 2. Comparative Sorting Algorithms
# =============================================================================


def merge_sort(arr: Sequence[T]) -> List[T]:
    """
    Stable divide-and-conquer Merge Sort.
    Guaranteed worst-case time: O(n log n).
    Auxiliary space: O(n).
    """
    if len(arr) <= 1:
        return list(arr)

    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    # Merge step
    merged: List[T] = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:  # <= ensures stability
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1

    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged


def quicksort(arr: List[T]) -> None:
    """
    In-place Randomized Quicksort.
    Average Time: O(n log n), Worst-case Time: O(n^2), Space: O(log n) call stack.
    """

    def _partition(low: int, high: int) -> int:
        pivot_idx = random.randint(low, high)
        arr[pivot_idx], arr[high] = arr[high], arr[pivot_idx]
        pivot = arr[high]

        i = low - 1
        for j in range(low, high):
            if arr[j] <= pivot:
                i += 1
                arr[i], arr[j] = arr[j], arr[i]
        arr[i + 1], arr[high] = arr[high], arr[i + 1]
        return i + 1

    def _quicksort(low: int, high: int) -> None:
        while low < high:
            pivot_idx = _partition(low, high)
            # Tail-call optimization: recurse on smaller partition, loop on larger
            if pivot_idx - low < high - pivot_idx:
                _quicksort(low, pivot_idx - 1)
                low = pivot_idx + 1
            else:
                _quicksort(pivot_idx + 1, high)
                high = pivot_idx - 1

    if len(arr) > 1:
        _quicksort(0, len(arr) - 1)


def heapsort(arr: List[T]) -> None:
    """
    In-place Heapsort using Max-Heap.
    Guaranteed worst-case time: O(n log n).
    Auxiliary Space: O(1).
    Note: Heapsort is inherently unstable.
    """
    n = len(arr)

    def _sift_down(start: int, end: int) -> None:
        root = start
        while 2 * root + 1 <= end:
            child = 2 * root + 1
            swap = root

            if arr[swap] < arr[child]:
                swap = child
            if child + 1 <= end and arr[swap] < arr[child + 1]:
                swap = child + 1

            if swap == root:
                return
            arr[root], arr[swap] = arr[swap], arr[root]
            root = swap

    # Phase 1: Build max-heap bottom-up in Floyd's O(n) time
    for i in range((n - 2) // 2, -1, -1):
        _sift_down(i, n - 1)

    # Phase 2: Repeatedly extract max and place at end
    for end in range(n - 1, 0, -1):
        arr[0], arr[end] = arr[end], arr[0]
        _sift_down(0, end - 1)


# =============================================================================
# 3. Non-Comparative Sorting Algorithms
# =============================================================================


def counting_sort(
    arr: Sequence[T],
    key: Callable[[T], int] = lambda x: x,  # type: ignore
    min_val: Optional[int] = None,
    max_val: Optional[int] = None,
) -> List[T]:
    """
    Stable Counting Sort for objects with integer keys.
    Time: O(n + K) where K = max_val - min_val + 1.
    Space: O(n + K).
    """
    if len(arr) <= 1:
        return list(arr)

    keys = [key(x) for x in arr]
    actual_min = min(keys) if min_val is None else min_val
    actual_max = max(keys) if max_val is None else max_val

    range_k = actual_max - actual_min + 1
    count = [0] * range_k

    # Step 1: Frequency histogram
    for k in keys:
        count[k - actual_min] += 1

    # Step 2: Cumulative prefix sums for stable positioning
    for i in range(1, range_k):
        count[i] += count[i - 1]

    # Step 3: Build output backwards to guarantee stability
    output: List[Optional[T]] = [None] * len(arr)
    for x in reversed(arr):
        k = key(x)
        idx = count[k - actual_min] - 1
        output[idx] = x
        count[k - actual_min] -= 1

    return output  # type: ignore


def radix_sort_lsd(arr: Sequence[int], base: int = 10) -> List[int]:
    """
    LSD (Least Significant Digit) Radix Sort for non-negative integers.
    Time: O(d * (n + base)) where d is the number of digits in max(arr).
    Space: O(n + base). Stable.
    """
    if len(arr) <= 1:
        return list(arr)

    for x in arr:
        if x < 0:
            raise ValueError("LSD Radix Sort implementation requires non-negative integers.")

    max_val = max(arr)
    exp = 1
    current = list(arr)

    while max_val // exp > 0:
        # Stable pass using counting sort on current digit
        current = counting_sort(
            current, key=lambda x: (x // exp) % base, min_val=0, max_val=base - 1
        )
        exp *= base

    return current


def bucket_sort(arr: Sequence[float]) -> List[float]:
    """
    Bucket Sort for floating point numbers uniformly distributed in [0, 1).
    Average Time: O(n), Worst-case Time: O(n^2) (if all items cluster into one bucket).
    Space: O(n).
    """
    n = len(arr)
    if n <= 1:
        return list(arr)

    for x in arr:
        if not (0.0 <= x < 1.0):
            raise ValueError("Bucket sort input elements must lie in [0, 1).")

    # Step 1: Create n empty buckets
    buckets: List[List[float]] = [[] for _ in range(n)]

    # Step 2: Scatter elements into buckets
    for x in arr:
        b_idx = int(n * x)
        buckets[b_idx].append(x)

    # Step 3: Sort individual buckets using stable Insertion Sort
    result: List[float] = []
    for bucket in buckets:
        # Standard Python insertion sort for small bucket
        for i in range(1, len(bucket)):
            val = bucket[i]
            j = i - 1
            while j >= 0 and bucket[j] > val:
                bucket[j + 1] = bucket[j]
                j -= 1
            bucket[j + 1] = val
        result.extend(bucket)

    return result


# =============================================================================
# 4. Streaming Top-K Selection
# =============================================================================


def streaming_top_k(stream: Iterable[T], k: int) -> List[T]:
    """
    Maintain the top-k largest elements from an arbitrary stream.
    Uses a min-heap of size k.
    Time Complexity: O(n log k) where n is the number of items in the stream.
    Space Complexity: O(k) memory.
    Returns the top-k elements sorted in descending order.
    """
    if k <= 0:
        return []

    min_heap: List[T] = []

    for item in stream:
        if len(min_heap) < k:
            heapq.heappush(min_heap, item)
        else:
            if item > min_heap[0]:
                heapq.heapreplace(min_heap, item)

    # Extract elements in descending order
    top_k: List[T] = []
    while min_heap:
        top_k.append(heapq.heappop(min_heap))
    top_k.reverse()
    return top_k


# =============================================================================
# Self-Test Verification Suite
# =============================================================================


def _run_self_tests() -> None:
    print("[*] Running Sorting and Searching test suite...")

    # Test 1: Binary Search exact match
    sorted_arr = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
    assert binary_search(sorted_arr, 23) == 5
    assert binary_search(sorted_arr, 2) == 0
    assert binary_search(sorted_arr, 91) == 9
    assert binary_search(sorted_arr, 15) == -1

    # Test 2: Binary Search predicate (first true)
    # Monotone predicate: x^2 >= 50 in [0, 100] -> first true at x = 8 (8^2 = 64)
    res = binary_search_predicate(0, 100, lambda x: x * x >= 50)
    assert res == 8

    # Test 3: Find Peak
    # Unimodal array [1, 3, 20, 4, 1, 0] -> peak at index 2 (value 20)
    peak_arr = [1, 3, 20, 4, 1, 0]
    peak_idx = find_peak(peak_arr)
    assert peak_idx == 2
    assert peak_arr[peak_idx] == 20

    # Test 4: Merge Sort
    raw = [64, 34, 25, 12, 22, 11, 90]
    sorted_res = merge_sort(raw)
    assert sorted_res == sorted(raw)

    # Stability test on Merge Sort
    pairs = [(2, "first"), (1, "a"), (2, "second"), (1, "b")]
    sorted_pairs = merge_sort(pairs)
    assert sorted_pairs == [(1, "a"), (1, "b"), (2, "first"), (2, "second")]

    # Test 5: Quicksort
    qs_arr = [42, 17, 88, 5, 23, 16, 99, 1]
    quicksort(qs_arr)
    assert qs_arr == [1, 5, 16, 17, 23, 42, 88, 99]

    # Test 6: Heapsort
    hs_arr = [10, -3, 25, 4, 8, 19, 0, 50, -10]
    heapsort(hs_arr)
    assert hs_arr == sorted([10, -3, 25, 4, 8, 19, 0, 50, -10])

    # Test 7: Counting Sort
    cs_arr = [4, 2, 2, 8, 3, 3, 1]
    assert counting_sort(cs_arr) == [1, 2, 2, 3, 3, 4, 8]

    # Test 8: Radix Sort LSD
    radix_arr = [170, 45, 75, 90, 802, 24, 2, 66]
    assert radix_sort_lsd(radix_arr) == sorted(radix_arr)

    # Test 9: Bucket Sort
    bucket_arr = [0.78, 0.17, 0.39, 0.26, 0.72, 0.94, 0.21, 0.12, 0.23, 0.68]
    assert bucket_sort(bucket_arr) == sorted(bucket_arr)

    # Test 10: Streaming Top-K
    stream = [15, 3, 100, 42, 8, 99, 101, 7, 50, 4]
    top_3 = streaming_top_k(stream, 3)
    assert top_3 == [101, 100, 99]

    print("[+] All Sorting and Searching self-tests passed successfully!")


if __name__ == "__main__":
    _run_self_tests()
