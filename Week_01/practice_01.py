"""ADSDS, 1-апта. Практикалық жұмыс №1 бойынша оқу үлгісі.

ЖИ көмегімен жасалған үлгі. Жеке тапсырудағы функцияларды студент өзі жазады.
Іске қосу: python Week_01/practice_01.py
"""

import platform
from timeit import repeat
import tracemalloc


def count_positive(a):
    count = 0
    for x in a:
        if x > 0:
            count += 1
    return count


def algorithm_a(n):
    return n + 1


def algorithm_b(n):
    count = 0
    i = 1
    while i < n:
        i *= 2
        count += 1
    return count


def algorithm_c(n):
    count = 0
    for _ in range(n):
        count += 1
    return count


def algorithm_d(n):
    count = 0
    for _ in range(n):
        for _ in range(n):
            count += 1
    return count


def baseline(a):
    deviations = []
    for x in a:
        deviations.append(abs(x - 10))
    return sum(deviations)


def improved(a):
    total = 0
    for x in a:
        total += abs(x - 10)
    return total


def measure_time(func, n, number):
    times = repeat(lambda: func(n), repeat=3, number=number)
    return min(times) / number * 1_000_000


def measure_memory(func, a):
    tracemalloc.start()
    try:
        func(a)
        _, peak = tracemalloc.get_traced_memory()
        return peak
    finally:
        tracemalloc.stop()


def run_count_examples():
    print("\n1. Оң элементтерді санау")
    cases = (
        ([-3, 5, 0, 7, -2, 4], 3),
        ([], 0),
        ([-8, -1, -6], 0),
        ([0, 2, -4, 9, 0, -1], 2),
    )
    for a, expected in cases:
        actual = count_positive(a)
        assert actual == expected, (a, expected, actual)
        print(f"{a} -> күтілді {expected}, нәтиже {actual}")

    a, positives = cases[0]
    print(f"Мысалдағы амал саны: {len(a)} + {positives} + 2 = {len(a) + positives + 2}")


def run_time_examples():
    print("\n2. Орындалу уақытын өлшеу")
    algorithms = (
        ("A", algorithm_a, 1000, 13),
        ("B", algorithm_b, 1000, 4),
        ("C", algorithm_c, 100, 12),
        ("D", algorithm_d, 5, 144),
    )
    for name, func, _, expected in algorithms:
        actual = func(12)
        assert actual == expected, (name, expected, actual)
        print(f"{name}(12) = {actual}")
    for n, expected in ((1, 0), (8, 3), (100, 7)):
        assert algorithm_b(n) == expected
    print(f"B(100) = {algorithm_b(100)}")

    labels = [name for name, _, _, _ in algorithms]
    sizes = (100, 200, 400)
    times = {
        n: [measure_time(func, n, calls) for _, func, calls, _ in algorithms]
        for n in sizes
    }
    print("Бір шақыру уақыты, мкс. repeat=3, number=(1000, 1000, 100, 5)")
    print(f"{'n':<18}" + "".join(f"{label:>12}" for label in labels))
    for n in sizes:
        print(f"{n:<18}" + "".join(f"{time:>12.4f}" for time in times[n]))
    ratios = [later / earlier for later, earlier in zip(times[400], times[200])]
    print(f"{'t(400) / t(200)':<18}" + "".join(f"{ratio:>12.3f}" for ratio in ratios))


def run_memory_examples():
    print("\n3. Қосымша жадты өлшеу")
    cases = (([8, 13, 10, 6], 9), ([], 0), ([-2, 10, 15, 9], 18))
    for a, expected in cases:
        original = a.copy()
        base_result = baseline(a)
        improved_result = improved(a)
        assert base_result == improved_result == expected, (a, expected, base_result, improved_result)
        assert a == original, "Кіріс тізімі өзгерген"
        print(f"{a} -> күтілді {expected}, Baseline {base_result}, Improved {improved_result}")

    print("tracemalloc peak, байт")
    for n in (1000, 10000):
        a = list(range(n))
        baseline_peak = measure_memory(baseline, a)
        improved_peak = measure_memory(improved, a)
        print(f"n={n}: Baseline={baseline_peak}, Improved={improved_peak}")


def main():
    print(f"{platform.python_implementation()} {platform.python_version()} | {platform.platform()}")
    run_count_examples()
    run_time_examples()
    run_memory_examples()


if __name__ == "__main__":
    main()
