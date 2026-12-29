import io

letters = ["r", "o", "y", "g", "b", "v"]
letters_sort = ["r", "v", "b", "g", "y", "o"]
n = len(letters)


def get_answer(input: list[str]) -> int:
    answer = 0
    for i in range(len(input) - 1):
        a = input[i]
        b = input[i + 1]
        ai = letters.index(a)
        bi = letters.index(b)

        x = 0
        if ai == bi:
            x = n
        elif ai > bi:
            x = n + (bi - ai)
        else:
            x = bi - ai
        answer += x

    return answer
    # test_deltas = [2,4,4,2]


def parse_input(file: io.TextIOWrapper) -> list[str]:
    input = list(file.read().rstrip())
    input.insert(0, "r")
    return input


def level_1(file: io.TextIOWrapper) -> int:
    return get_answer(parse_input(file))


# u could also just count each input but who got time for dat
def level_2(file: io.TextIOWrapper) -> int:
    input = parse_input(file)
    input = sorted(input, key=lambda v: letters_sort.index(v))
    return get_answer(input)
