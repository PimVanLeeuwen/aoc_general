"""
Day 11 - Sprawling Warehouse
Year: 2026

Interpret warehouse instructions and find every location for an item.
"""

# Common imports: remove the unused ones before publishing.

# Shared helpers (solutions/aoc_utils.py), loaded automatically on the site.
from aoc_utils import ints, lines


def parse_rules(rows: list[str]):
    """Parse each instruction once into forward and backward function."""
    rules = []
    inverse_rules = []

    for row in rows:
        # Split the instruction into the operation and the optional condition (if present).
        instruction, *condition = row.split(" if ")

        # either addition or subtraction operation
        addition = instruction.split()[3] == "+"

        # The value to add or subtract
        value = ints(instruction)[0]

        # The optional condition operator and threshold (if present)
        operator = condition[0].split()[1] if condition else None
        threshold = ints(condition[0])[0] if condition else 0

        # Regular rules _apply_rule
        rules.append(
            lambda acc, is_addition=addition, val=value, cond=operator, limit=threshold:
                _apply_rule(acc, is_addition, val, cond, limit)
        )

        # Inverse rules _apply_rule_backwards
        inverse_rules.append(
            lambda intervals, is_addition=addition, val=value, cond=operator, limit=threshold:
                _apply_rule_backwards(intervals, is_addition, val, cond, limit)
        )

    return rules, inverse_rules


def _apply_rule(acc: int, is_addition: bool, value: int, operator: str | None, threshold: int) -> int:
    if (operator == "<" and acc >= threshold) or (operator == ">" and acc <= threshold):
        return acc
    return acc + value if is_addition else value - acc


def _apply_rule_backwards(intervals: list[tuple[int, int]], is_addition: bool, value: int,
                          operator: str | None, threshold: int) -> list[tuple[int, int]]:
    result = []

    # For every possible answer value. determine range of possible input values.
    for low, high in intervals:
        if is_addition:
            before_low, before_high = low - value, high - value
        else:
            before_low, before_high = value - high, value - low

        if operator == "<":
            result.append((before_low, min(before_high, threshold - 1)))
            result.append((max(low, threshold), high))
        elif operator == ">":
            result.append((max(before_low, threshold + 1), before_high))
            result.append((low, min(high, threshold)))
        else:
            result.append((before_low, before_high))

    # Merge overlapping intervals
    merged = []
    for low, high in sorted(result):
        if low > high:
            continue
        if merged and low <= merged[-1][1] + 1:
            merged[-1] = (merged[-1][0], max(merged[-1][1], high))
        else:
            merged.append((low, high))
    return merged


def solve(puzzle_input: str) -> tuple[str, str]:
    """Return (part1_answer, part2_answer)."""
    rows = lines(puzzle_input)
    rules, inverse_rules = parse_rules(rows)

    # Part 1, follow the rules
    part1 = 2026
    for rule in rules:
        part1 = rule(part1)

    # Part 2, work backwards keeping track of all possible answers of that line (starting with just 2026).
    possible_locations = [(2026, 2026)]
    for inverse_rule in reversed(inverse_rules):
        possible_locations = inverse_rule(possible_locations)
    part2 = str(sum(high - low + 1 for low, high in possible_locations))

    return str(part1), part2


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
