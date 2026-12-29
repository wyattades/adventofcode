import io
from collections.abc import Iterator


class Problem:
    w: int
    h: int
    input: list[list[bool]]
    allow_diags: bool

    def __init__(self, file: io.TextIOWrapper, allow_diags: bool):
        self.input = [
            [self.parse_cell(cell) for cell in list(row.rstrip())] for row in file
        ]
        self.w = len(self.input[0])
        self.h = len(self.input)
        self.allow_diags = allow_diags

    def parse_cell(self, cell: str) -> bool:
        if cell == "#":
            return True
        elif cell == ".":
            return False
        else:
            raise ValueError(f"invalid cell: '{cell}'")

    def is_hashtag(self, x: int, y: int) -> bool:
        return 0 <= x < self.w and 0 <= y < self.h and self.input[y][x]

    def iter_hashtags(
        self, x1: int, y1: int, x2: int, y2: int
    ) -> Iterator[tuple[int, int]]:
        for y in range(y1, min(self.h, y2)):
            row = self.input[y]
            for x in range(x1, min(self.w, x2)):
                val = row[x]
                if val:
                    yield (x, y)

    def answer(self):
        num_squares = 0
        for tx, ty in self.iter_hashtags(0, 0, self.w, self.h):
            for rx, ry in self.iter_hashtags(tx + 1, ty, self.w, self.h):
                dx = rx - tx
                dy = ry - ty

                if not self.allow_diags and dy != 0:
                    continue

                found = self.is_hashtag(tx - dy, ty + dx) and self.is_hashtag(
                    rx - dy, ry + dx
                )
                if found:
                    num_squares += 1
        return num_squares


def level_1(file: io.TextIOWrapper) -> int:
    return Problem(file=file, allow_diags=False).answer()


def level_2(file: io.TextIOWrapper) -> int:
    return Problem(file=file, allow_diags=False).answer()
