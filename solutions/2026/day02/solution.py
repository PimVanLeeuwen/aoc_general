"""
Day 02 - Fulminating Farmland
Year: 2026

Find out how far a Farming robot can go.
"""

def solve(puzzle_input: str) -> tuple[str, str]:
    """Return (part1_answer, part2_answer)."""

    waypoints = 5000 * 'roygbv'
    order = "rvbgyo"

    # Part 1
    index = 0
    for i in puzzle_input:
        index = next((k for k in range(index + 1, len(waypoints)) if waypoints[k] == i), -1)
    part1 = str(index)

    # Part 2
    input2 = "".join(sorted(puzzle_input, key=order.index))
    index = 0
    for i in input2:
        index = next((k for k in range(index + 1, len(waypoints)) if waypoints[k] == i), -1)
    part2 = str(index)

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
