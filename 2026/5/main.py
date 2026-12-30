import itertools
import re
import sys
from collections.abc import Iterator


def replace_digits(val: int, old: int, new: int) -> int:
    return int(str(val).replace(str(old), str(new)))


# e.g. 420 -> "0o644" -> 644
def to_oct(val: int):
    return int(oct(val)[2:])


# e.g. [0->7] [/2] [1] [*8] [1->9] [oct] [*7] [bksp] [3]
def exec_cmd(val: int, cmd: str) -> int:
    if m := re.search(r"^(\d)$", cmd):
        return val * 10 + int(m[1])
    elif m := re.search(r"^(\d)->(\d)$", cmd):
        return replace_digits(val, int(m[1]), int(m[2]))
    elif m := re.search(r"^/(\d)$", cmd):
        return val // int(m[1])
    elif m := re.search(r"^\*(\d)$", cmd):
        return val * int(m[1])
    elif cmd == "oct":
        return to_oct(val)
    elif cmd == "bksp":
        return val // 10
    else:
        raise ValueError(f"Invalid cmd: {cmd}")


def permutations(items: list[str], max_n: int) -> Iterator[tuple[str, ...]]:
    for n in range(1, max_n + 1):
        yield from itertools.product(items, repeat=n)


def level_1(raw_input: str) -> int:
    cmds = [cmd[1:-1] for cmd in raw_input.rstrip().split(" ")]
    print(f"cmds: {cmds}")

    vals: Set[int] = set()
    for perm in permutations(cmds, 3):
        out = 0
        for cmd in perm:
            out = exec_cmd(out, cmd)
        vals.add(out)

    return sum(vals)


# Increase the limit for level 2
sys.setrecursionlimit(5000)

max_val = 9999


def level_2(raw_input: str) -> int:
    cmds = [cmd[1:-1] for cmd in raw_input.rstrip().split(" ")]
    print(f"cmds: {cmds}")

    vals: set[int] = set()

    def search_vals(val: int, cmd: str, depth: int = 0):
        next_val = exec_cmd(val, cmd)
        if next_val > max_val:
            return
        if next_val in vals:
            return
        vals.add(next_val)

        # in practice, our max depth is ~3809
        if depth >= 5000:
            print(f"max depth: {next_val} {cmd}")
            return

        for other in cmds:
            search_vals(next_val, other, depth + 1)

    for cmd in cmds:
        search_vals(0, cmd)

    return sum(vals)


def assert_same_elements(a: list, b: list):
    a = sorted(a, key=lambda it: str(it))
    b = sorted(b, key=lambda it: str(it))
    assert a == b, f"{a} != {b}"


def tests():
    actual = list(permutations(["a", "b", "c"], 2))
    expected = [
        ("a",),
        ("b",),
        ("c",),
        ("a", "a"),
        ("a", "b"),
        ("a", "c"),
        ("b", "a"),
        ("b", "b"),
        ("b", "c"),
        ("c", "a"),
        ("c", "b"),
        ("c", "c"),
    ]
    assert_same_elements(actual, expected)

    assert to_oct(123) == 173

    assert replace_digits(101, 1, 8) == 808


# tests()
