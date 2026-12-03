"""
Day 03 - Foggy Forest
Year: 2026

Count squares whose four corners all contain trees, including rotated squares.
"""

# Shared helpers (solutions/aoc_utils.py), loaded automatically on the site.
from aoc_utils import lines, parse_grid


def solve(puzzle_input: str) -> tuple[str, str]:
    """Return (part1_answer, part2_answer)."""
    rows = lines(puzzle_input)
    grid = parse_grid(puzzle_input)

    trees = {position for position, char in grid.items() if char == "#"}

    part1, part2 = 0, 0

    for row, col in trees:
        for r in range(1, len(rows[0])):
            if (
                    grid.get((row + r, col)) == "#"
                    and grid.get((row, col + r)) == "#"
                    and grid.get((row + r, col + r)) == "#"
            ):
                part1 += 1

    for row, col in trees:
        for next_row, next_col in trees:
            dr = next_row - row
            dc = next_col - col
            # take two corners of a potential square

            if dr < 0 or dc <= 0:
                continue

            # other two corners
            if (row + dc, col - dr) in trees and (next_row + dc, next_col - dr) in trees:
                part2 += 1

    # Part 1
    part1 = str(part1)

    # Part 2
    part2 = str(part2)

    return part1, part2


# ── Optional visualizer ────────────────────────────────────────────────────────
# Uncomment and implement to enable the Visualization tab in the portfolio.
#
# def visualize(puzzle_input: str):
#     """Yield visualization frames (up to ~500 recommended)."""
#     rows = lines(puzzle_input)
#
#     # Grid frame – renders as a pixel canvas:
#     yield {
#         "type": "grid",
#         "cells": [list(row) for row in rows],
#         "colors": {"#": "#00ff41", ".": "#0f0f23"},   # cell → hex color
#         "delay": 100,   # ms before advancing to next frame
#     }
#
#     # Text frame – renders as monospace text:
#     yield {
#         "type": "text",
#         "lines": ["Step 1", "Value: 42"],
#         "delay": 300,
#     }
