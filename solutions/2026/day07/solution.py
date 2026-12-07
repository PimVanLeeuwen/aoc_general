"""
Day 07 - Lava Flows
Year: 2026

Follow location instructions to find the shovel and the buried X.
"""

from z3 import ArithRef, Real, Solver

# Shared helpers (solutions/aoc_utils.py), loaded automatically on the site.
from aoc_utils import lines


def solve(puzzle_input: str) -> tuple[str, str]:
    """Return (part1_answer, part2_answer)."""
    rows = lines(puzzle_input)

    locations: dict[str, tuple[ArithRef, ArithRef]] = {}

    def location(name: str) -> tuple[ArithRef, ArithRef]:
        if name not in locations:
            locations[name] = Real(f"{name}_x"), Real(f"{name}_y")
        return locations[name]

    solver = Solver()
    for row in rows:
        name, instruction = row.split(" is ")
        x, y = location(name)
        match instruction.split():
            case ["at", coordinates]:
                cx, cy = map(int, coordinates.split(","))
                solver.add(x == cx, y == cy)
            case [offset, "from", origin]:
                dx, dy = map(int, offset.split(","))
                ox, oy = location(origin)
                solver.add(x == ox + dx, y == oy + dy)
            case ["between", first, "and", second]:
                ax, ay = location(first)
                bx, by = location(second)
                solver.add(2 * x == ax + bx, 2 * y == ay + by)

    solver.check()
    model = solver.model()

    # Part 1
    x, y = locations["SHOVEL"]
    part1 = f"{model[x]},{model[y]}"

    # Part 2
    if "X" in locations:
        x, y = locations["X"]
        part2 = f"{model[x]},{model[y]}"
    else:
        part2 = "X not found"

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
