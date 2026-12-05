"""
Day 05 - Rhythmic Factory
Year: 2026

Find every value a fancy microwave can display using its unusual buttons.
"""

from typing import Callable

def parse_step(button: str) -> Callable[[int], int]:
    label = button[1:-1]

    # [oct]
    if label == "oct":
        return lambda value: int(format(value, "o"))

    # [bksp]
    if label == "bksp":
        return lambda value: value // 10

    # [A->B]
    if "->" in label:
        source, replacement = label.split("->")
        return lambda value: int(str(value).replace(source, replacement))

    operator = label[0] if label[0] in "*/" else ""
    digits = label[1:] if operator else label

    # [*A}
    if operator == "*":
        return lambda value: value * int(digits)

    # [/A]
    if operator == "/":
        return lambda value: value // int(digits)

    # [A]
    return lambda value: int(str(value) + digits)


def solve(puzzle_input: str) -> tuple[str, str]:
    """Return (part1_answer, part2_answer)."""
    steps = [parse_step(button) for button in puzzle_input.split()]
    values = set()

    # DFS to stop after 3 steps
    def dfs(value: int, remaining: int) -> None:
        values.add(value)
        if remaining:
            for step in steps:
                dfs(step(value), remaining - 1)

    dfs(0, 3)

    # Part 1
    part1 = str(sum(values))

    # Part 2 DFS with custom stop condition
    seen = {0}
    stack = [0]

    while stack:
        value = stack.pop()
        for step in steps:
            new_value = step(value)
            if new_value <= 9999 and new_value not in seen:
                seen.add(new_value)
                stack.append(new_value)

    part2 = str(sum(seen))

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
