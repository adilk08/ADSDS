from random import Random
from timeit import repeat


def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)


def recursive_sum(n):
    if n == 0:
        return 0
    return n + recursive_sum(n - 1)


def linear_search(a, target):
    checks = 0
    for i in range(len(a)):
        checks += 1
        if a[i] == target:
            return i, checks
    return -1, checks


def binary_search(a, target):
    left, right = 0, len(a) - 1
    checks = 0
    while left <= right:
        mid = (left + right) // 2
        checks += 1
        if a[mid] == target:
            return mid, checks
        elif a[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1, checks


def insertion_sort(a):
    a = a.copy()
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0 and a[j] > key:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = key
    return a


def merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def merge_sort(a):
    if len(a) <= 1:
        return a.copy()
    mid = len(a) // 2
    left = merge_sort(a[:mid])
    right = merge_sort(a[mid:])
    return merge(left, right)


def quick_sort(a):
    if len(a) <= 1:
        return a.copy()
    pivot = a[len(a) // 2]
    smaller = [x for x in a if x < pivot]
    equal = [x for x in a if x == pivot]
    greater = [x for x in a if x > pivot]
    return quick_sort(smaller) + equal + quick_sort(greater)


def measure_time(func, a):
    times = repeat(lambda: func(a), repeat=3, number=5)
    return min(times) / 5 * 1_000_000


def swap(s):
    if len(s) >= 2:
        s[-1], s[-2] = s[-2], s[-1]


def push(src, dst):
    if src:
        dst.append(src.pop())


def rotate(s):
    if len(s) >= 2:
        s.insert(0, s.pop())


def reverse_rotate(s):
    if len(s) >= 2:
        s.append(s.pop(0))


def checker(original, a, b):
    return a == sorted(original) and b == []


def run_recursion_tests():
    assert factorial(0) == 1
    assert factorial(3) == 6
    assert recursive_sum(0) == 0
    assert recursive_sum(3) == 6
    print("Рекурсия: 4 тест өтті")


def run_search_tests():
    a = [2, 5, 8, 12, 16, 23, 38]
    for search in (linear_search, binary_search):
        assert search(a, 16)[0] == 4
        assert search(a, 9)[0] == -1
        assert search([], 2) == (-1, 0)
    assert binary_search(a, 16) == (4, 3)

    a = list(range(1, 101))
    for target in [100, 101]:
        print(target, linear_search(a, target), binary_search(a, target))


def run_sorting_tests():
    cases = [[], [7], [4, 2, 3, 1], [3, 1, 3, -2], [5, 5, 5]]
    for sort in (insertion_sort, merge_sort, quick_sort):
        for a in cases:
            original = a.copy()
            result = sort(a)
            assert result == sorted(original)
            assert result is not a
            assert a == original
    assert merge([2, 5], [1, 4]) == [1, 2, 4, 5]
    print("Сұрыптау: 15 кіріс тексерілді")

    rng = Random(42)
    for n in [100, 1000]:
        a = [rng.randint(-1000, 1000) for _ in range(n)]
        print("n =", n)
        for sort in (insertion_sort, merge_sort, quick_sort):
            print(sort.__name__, measure_time(sort, a))


def run_stack_tests():
    a = [3, 1, 2]
    swap(a)
    assert a == [3, 2, 1]
    a, b = [3, 1, 2], []
    push(a, b)
    assert a == [3, 1] and b == [2]
    a = [3, 1, 2]
    rotate(a)
    assert a == [2, 3, 1]
    reverse_rotate(a)
    assert a == [3, 1, 2]

    for operation in (swap, rotate, reverse_rotate):
        empty, single = [], [1]
        operation(empty)
        operation(single)
        assert empty == [] and single == [1]
    empty, other = [], [4]
    push(empty, other)
    assert empty == [] and other == [4]

    a, b = [3, 2, 1], []
    push(a, b)
    print("push(A, B)", a, b)
    swap(a)
    print("swap(A)", a, b)
    push(b, a)
    print("push(B, A)", a, b)
    rotate(a)
    print("rotate(A)", a, b)
    assert checker([3, 2, 1], a, b)
    print("checker:", checker([3, 2, 1], a, b))


if __name__ == "__main__":
    run_recursion_tests()
    run_search_tests()
    run_sorting_tests()
    run_stack_tests()
