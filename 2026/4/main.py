import math
from io import TextIOWrapper

colors = ["r", "g", "b", "o", "y", "v"]


def does_repeat(whole_line: str, substr: str) -> str | None:
    # for each char of substr, does it match the offsetted char of whole_line
    n = len(substr)
    wn = len(whole_line)
    iterations = math.ceil(wn / n)

    # fill in any "?"s in the substr
    r_substr = list(substr)
    for si in range(n):
        char_ss = r_substr[si]
        if char_ss != "?":
            continue
        for it in range(1, iterations):
            if it * n + si >= wn:
                break
            char_wl = whole_line[it * n + si]
            if char_wl == "?" or char_ss == char_wl:
                continue
            if char_ss != "?":
                return None
            r_substr[si] = char_ss = char_wl

    for it in range(iterations):
        offset = it * n
        remaining_count = wn - offset
        for si in range(min(n, remaining_count)):
            char_ss = r_substr[si]
            char_wl = whole_line[si + offset]
            if not (char_ss == char_wl or char_ss == "?" or char_wl == "?"):
                return None

    return "".join(r_substr)


def min_instrs(chars: str) -> int:
    for l in range(1, len(chars) + 1):
        ans = does_repeat(chars, chars[0:l])
        if ans:
            # print(f"{chars} -> {ans}")
            return l
    raise ValueError(f"no solution: {chars}")


def level_1(file: TextIOWrapper):
    return sum([min_instrs(chars.rstrip()) for chars in file])


def level_2(file: TextIOWrapper):
    return min_instrs(file.read().replace("\n", ""))


# tests = [
#     ("????vbvy", 4),
#     ("?????b?b", 1),
#     ("yr", 2),
#     ("rgbrgbrgbr", 3),
#     ("??bg?v??", 4),
#     ("??????", 1),
#     ("o??v???y", 5),
#     ("??b?????", 1),
#     ("???y", 1),
#     ("??????", 1),
#     ("y?", 1),
# ]
# RED = "\033[31m"
# GREEN = "\033[32m"
# RESET = "\033[0m"
# for chars, expected in tests:
#     actual = min_instrs(chars)
#     print(
#         f"{GREEN if actual == expected else RED}answer({chars})={actual} (expected: {expected}){RESET}"
#     )
