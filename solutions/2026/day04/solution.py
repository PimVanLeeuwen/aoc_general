"""
Day 04 - Perilous Pier
Year: 2026

Find the shortest repeating instructions that reproduce each damaged barcode.
"""

# Shared helpers (solutions/aoc_utils.py), loaded automatically on the site.
from aoc_utils import lines

def min_instructions(barcode: str) -> int:
    """Return the shortest repeating combination for a barcode."""

    # Keep trying to map the string to a repeating pattern where ? are free
    # As soon as we find a contradiction, we know we need to increase the length
    for length in range(1, len(barcode)):
        colors = {}
        for index, color in enumerate(barcode):
            # free
            if color == "?":
                continue
            position = index % length

            # contradiction
            if position in colors and colors[position] != color:
                break

            # fill that position, if not yet done
            colors[position] = color
        else:
            # successfully mapped the string to a repeating pattern of this length
            return length
    return len(barcode)


def solve(puzzle_input: str) -> tuple[str, str]:
    """Return (part1_answer, part2_answer)."""
    rows = lines(puzzle_input)

    # Part 1
    part1 = sum(min_instructions(row) for row in rows)

    # Part 2
    part2 = min_instructions("".join(rows))

    return str(part1), str(part2)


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
