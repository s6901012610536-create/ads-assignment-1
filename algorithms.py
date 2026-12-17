from __future__ import annotations


def sum_divisible_in_range(low: int, high: int, k: int) -> int:
    """Return the sum of all integers x in [low, high] divisible by k (k > 0).

    - Return 0 if low > high or if no integer in [low, high] is divisible by k.
    - Must handle negative, zero, and very large ranges (up to 10^12).

    Target Time Complexity: O(1)
    """
    # TODO (Commit 3): Implement in O(1) time without looping over the range
    if low > high:
        return 0

    Min = low + ((-low) % k)
    Max = high - (high % k)
    if Min > Max:
        return 0

    Sum = ( Max- Min) // k + 1
    return Sum * (Min + Max) // 2


def find_balance_point(weights: list[int]) -> int:
    """Return the smallest index i where the sum of elements to the left of i
    equals the sum of elements to the right of i.

    - The sum of an empty left or right side is 0.
    - Return -1 if no such index exists (including an empty list).
    - Elements may be negative, zero, or positive.

    Examples:
        [1, 7, 3, 6, 5, 6] -> 3  (1+7+3 == 5+6)
        [5, 3, -3]         -> 0  (0 == 3 + (-3))
        [1, 2, 3]          -> -1

    Target Time Complexity: O(n)
    """
    # TODO (Commit 4): Implement in O(n) time (avoid nested loops or slicing sum)
    total = sum(weights)
    l_sum = 0

    for i, w in enumerate(weights):
        r_sum = total - l_sum - w
        if l_sum == r_sum:
            return i
        l_sum += w

    return -1


def has_schedule_conflict(slots: list[tuple[int, int]]) -> bool:
    """Return True if any two half-open time slots [start, end) overlap; False otherwise.

    - Each slot is a tuple (start, end) with start < end.
    - Touching boundaries do NOT overlap: (1, 3) and (3, 5) -> False.
    - Identical or partially overlapping slots DO overlap: (2, 5) and (4, 7) -> True.
    - Empty list or a single slot has no conflict (-> False).

    Target Time Complexity: O(n log n)
    """
    # TODO (Commit 5): Implement in O(n log n) time without checking all pairs
    if len(slots) <= 1:
        return False

    sorted_slots = sorted(slots)
    _, prev_end = sorted_slots[0]

    for start, end in sorted_slots[1:]:
        if start < prev_end:
            return True
        if end > prev_end:
            prev_end = end

    return False
