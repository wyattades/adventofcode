from io import TextIOWrapper


def max_n(nums: list[int], n: int, reverse=False) -> list[int]:
    h: dict[int, int] = {}

    for a in nums:
        h[a] = (h.get(a) or 0) + 1

    s = sorted(h.items(), reverse=reverse, key=lambda item: item[1])

    s = s[0:n]

    return [item[0] for item in s]


def level_1(file: TextIOWrapper, reverse=False) -> int:
    input = [int(line.rstrip()) for line in file]

    n = 3
    max = max_n(input, n, reverse=reverse)

    answer = 1
    for x in max:
        answer *= x

    return answer


def level_2(file: TextIOWrapper) -> int:
    return level_1(file, reverse=True)
