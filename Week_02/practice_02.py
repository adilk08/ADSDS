"""ADSDS, 2-апта бойынша оқу үлгісі

ЖИ көмегімен жасалған оқу үлгісі, жеке тапсыруға арналған іске асыруды студент өзі жазады
Іске қосу: python Week_02/practice_02.py
"""

from collections import deque
import platform
from statistics import median
from timeit import repeat


class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class SinglyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def append(self, value):
        node = Node(value)
        if self.tail is None:
            self.head = node
        else:
            self.tail.next = node
        self.tail = node

    def insert_after(self, target, value):
        current = self.head
        while current is not None:
            if current.data == target:
                node = Node(value)
                node.next = current.next
                current.next = node
                if current is self.tail:
                    self.tail = node
                return True
            current = current.next
        return False

    def to_list(self):
        values = []
        current = self.head
        while current is not None:
            values.append(current.data)
            current = current.next
        return values


class Stack:
    def __init__(self):
        self._items = []

    def push(self, value):
        self._items.append(value)

    def pop(self):
        if self.is_empty():
            raise IndexError("Стек бос")
        return self._items.pop()

    def peek(self):
        if self.is_empty():
            raise IndexError("Стек бос")
        return self._items[-1]

    def is_empty(self):
        return not self._items

    def size(self):
        return len(self._items)

    def snapshot(self):
        """Трассировка үшін түбінен үстіне қарай көшірме қайтарады"""
        return self._items.copy()


def balanced_parentheses(text):
    stack = Stack()
    for char in text:
        if char == "(":
            stack.push(char)
        elif char == ")":
            if stack.is_empty():
                return False
            stack.pop()
    return stack.is_empty()


def array_trace():
    labels = ["A", "B", "C", "D"]
    rows = []

    shifts = len(labels) - 1
    labels.insert(1, "X")
    rows.append(("insert(1, X)", labels.copy(), shifts))

    shifts = len(labels) - 3 - 1
    removed = labels.pop(3)
    assert removed == "C"
    rows.append(("pop(3)", labels.copy(), shifts))

    labels.append("E")
    rows.append(("append(E)", labels.copy(), 0))

    assert [state for _, state, _ in rows] == [
        ["A", "X", "B", "C", "D"], ["A", "X", "B", "D"], ["A", "X", "B", "D", "E"],
    ]
    return rows


def linked_examples():
    linked = SinglyLinkedList()
    assert linked.head is None and linked.tail is None and linked.to_list() == []
    assert not linked.insert_after("Z", "Y")
    linked.append("A")
    first = linked.head
    assert first is linked.tail and first.data == "A" and first.next is None

    linked.append("B")
    linked.append("C")
    inserted = linked.insert_after("B", "X")
    state = linked.to_list()
    assert inserted and state == ["A", "B", "X", "C"]

    missing = linked.insert_after("Z", "Y")
    unchanged = linked.to_list()
    assert not missing and unchanged == state

    assert linked.insert_after("C", "D")
    assert linked.tail.data == "D" and linked.tail.next is None
    assert linked.to_list() == ["A", "B", "X", "C", "D"]
    return inserted, state, missing, unchanged, first.data


def stack_trace():
    stack = Stack()
    assert stack.is_empty() and stack.size() == 0
    for operation in (stack.pop, stack.peek):
        try:
            operation()
        except IndexError:
            continue
        raise AssertionError("Бос стек IndexError беруі керек")

    commands = (
        ('push("A")', lambda: stack.push("A")),
        ('push("B")', lambda: stack.push("B")),
        ("peek()", stack.peek),
        ("pop()", stack.pop),
        ('push("C")', lambda: stack.push("C")),
    )
    rows = []
    for label, operation in commands:
        result = operation()
        rows.append((label, result, stack.snapshot()))

    assert rows[2][1:] == ("B", ["A", "B"])
    assert rows[3][1:] == ("B", ["A"])
    assert stack.snapshot() == ["A", "C"] and stack.size() == 2 and not stack.is_empty()
    return rows


PARENTHESES_CASES = (
    ("(a + b)", True),
    ("((a + b)", False),
    ("a + b)", False),
    ("(()())", True),
    (")(", False),
    ("", True),
    ("abc", True),
)


def parentheses_examples():
    rows = []
    for expression, expected in PARENTHESES_CASES:
        actual = balanced_parentheses(expression)
        assert actual is expected, (expression, expected, actual)
        rows.append((expression, expected, actual))
    return rows


def queue_trace():
    queue = deque()
    rows = []
    for value in ("A", "B", "C"):
        queue.append(value)
        rows.append((f"enqueue {value}", queue[0], list(queue), queue[-1], None))
    served = queue.popleft()
    rows.append(("dequeue", queue[0], list(queue), queue[-1], served))
    assert served == "A" and list(queue) == ["B", "C"]
    return rows


def deque_trace():
    requests = deque(["B", "C"])
    rows = []
    requests.append("D")
    rows.append(("append(D)", list(requests), None))
    requests.appendleft("URGENT")
    rows.append(("appendleft(URGENT)", list(requests), None))
    first = requests.popleft()
    rows.append(("popleft()", list(requests), first))
    last = requests.pop()
    rows.append(("pop()", list(requests), last))
    assert (first, last, list(requests)) == ("URGENT", "D", ["B", "C"])
    return rows


def list_queue(n):
    q = list(range(n))
    while q:
        q.pop(0)


def deque_queue(n):
    q = deque(range(n))
    while q:
        q.popleft()


def measure(func, n):
    return min(repeat(lambda: func(n), repeat=3, number=1))


SIZES = (1000, 2000, 4000)
ROUNDS = 5


def benchmark():
    samples = {n: [[], []] for n in SIZES}
    for _ in range(ROUNDS):
        for n in SIZES:
            samples[n][0].append(measure(list_queue, n))
            samples[n][1].append(measure(deque_queue, n))
    return {n: tuple(map(median, samples[n])) for n in SIZES}


def display(value):
    if value is None:
        return "—"
    if isinstance(value, list):
        return "[" + ", ".join(value) + "]"
    return str(value)


def main():
    print(f"{platform.python_implementation()} {platform.python_version()} | {platform.platform()}")
    print("\n1  Массив пен бір бағытты байланысқан тізім")
    for command, state, shifts in array_trace():
        print(f"{command}: {display(state)}, жылжу саны {shifts}")
    inserted, state, missing, unchanged, first = linked_examples()
    print(f"B-дан кейін X: {inserted}, {display(state)}")
    print(f"Z іздеу: {missing}, {display(unchanged)}")
    print(f"Бос тізімге алғашқы {first} қосылғанда head пен tail бір түйінге сілтейді")

    print("\n2  Стек және жақшалар")
    for command, result, state in stack_trace():
        print(f"{command}: {display(result)}, {display(state)}")
    for expression, expected, actual in parentheses_examples():
        print(f"{expression!r}: күтілетін {expected}, нақты {actual}")

    print("\n3  Кезек, дек және өнімділік")
    for command, front, state, rear, result in queue_trace():
        print(f"{command}: FRONT={front}, {display(state)}, REAR={rear}, қайтарды {display(result)}")
    for command, state, result in deque_trace():
        print(f"{command}: {display(state)}, қайтарды {display(result)}")

    measurements = benchmark()
    print(f"\nСекунд | repeat=3, number=1, {ROUNDS} раундтың медианасы")
    print(f"{'n':>8}{'list.pop(0)':>16}{'deque.popleft()':>19}")
    for n, (list_time, deque_time) in measurements.items():
        print(f"{n:>8}{list_time:>16.9f}{deque_time:>19.9f}")
    list_ratio, deque_ratio = (t2 / t1 for t1, t2 in zip(measurements[2000], measurements[4000]))
    print(f"t(4000)/t(2000): list={list_ratio:.3f}, deque={deque_ratio:.3f}")


if __name__ == "__main__":
    main()
