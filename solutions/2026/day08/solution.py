"""
Day 08 - Word Pass
Year: 2026

Generate a password from a seed by appending reversed slices.
"""

import math

# Shared helpers (solutions/aoc_utils.py), loaded automatically on the site.
from aoc_utils import ints, lines


def solve(puzzle_input: str) -> tuple[str, str]:
    """Return (part1_answer, part2_answer)."""
    rows = lines(puzzle_input)
    seed = rows[0].split(": ", 1)[1]
    start = ints(rows[1])[0] - 1
    length = ints(rows[2])[0]

    # Part 1
    letters = seed
    step = 1
    while len(letters) < start + length:
        copied = letters[step - 1:2 * step - 1]
        letters += copied[::-1]
        step += 1

    part1 = letters[start:start + length]

    # Part 2
    start += 100000000000000

    def letter_at(position: int) -> str:
        while position >= len(seed):
            distance = position - len(seed)
            step = (math.isqrt(8 * distance + 1) + 1) // 2
            previous_length = len(seed) + step * (step - 1) // 2
            offset = position - previous_length
            position = 2 * step - 2 - offset
        return seed[position]

    part2 = "".join(letter_at(position) for position in range(start, start + length))

    return part1, part2
