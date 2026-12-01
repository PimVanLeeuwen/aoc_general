"""
Day 01 - Dusty Shed
Year: 2026

Count container ID frequencies and identify the most and least common IDs..
"""

# Common imports: remove the unused ones before publishing.
from math import prod
from collections import Counter

# Shared helpers (solutions/aoc_utils.py), loaded automatically on the site.
from aoc_utils import lines


def solve(puzzle_input: str) -> tuple[str, str]:
    """Return (part1_answer, part2_answer)."""
    rows = [int(l) for l in lines(puzzle_input)]

    part_1_int = prod(item for item, _ in Counter(rows).most_common(3))
    part_2_int = prod(item for item, _ in Counter(rows).most_common()[-3:])

    # Part 1
    part1 = str(part_1_int)

    # Part 2
    part2 = str(part_2_int)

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
