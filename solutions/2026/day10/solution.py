"""
Day 10 - Icy Expanse
Year: 2026

Guide groups of robots to shelters while minimizing instructions.
"""

import math
from collections import deque
from heapq import heappop, heappush

# Shared helpers (solutions/aoc_utils.py), loaded automatically on the site.
from aoc_utils import DIRS_4, bfs_distances, neighbors, parse_grid, sections


def minimum_instructions(region: str) -> int:
    """Part 1: Return the minimum number of instructions to get all robots to shelters."""
    grid = parse_grid(region)
    paths = {position for position, tile in grid.items() if tile != "#"}
    robots = [position for position, tile in grid.items() if tile == "@"]
    shelters = [position for position, tile in grid.items() if tile == "S"]

    distances = [
        bfs_distances(robot, lambda position: neighbors(position, paths))
        for robot in robots
    ]

    def assign(robot: int, occupied: set[int]) -> int:
        # If all robots have been assigned to shelters, return 0 (base case).
        if robot == len(robots):
            return 0

        costs = []
        for index, shelter in enumerate(shelters):
            if index not in occupied and shelter in distances[robot]:
                cost = distances[robot][shelter]
                cost += assign(robot + 1, occupied | {index})
                costs.append(cost)

        return min(costs)

    return assign(0, set())


def minimum_broadcast_instructions(region: str) -> int:
    """Part 2: Return the minimum number of broadcast instructions to get all robots to shelters."""
    grid = parse_grid(region)
    paths = {position for position, tile in grid.items() if tile != "#"}
    robots = tuple(sorted(position for position, tile in grid.items() if tile == "@"))
    shelters = {position for position, tile in grid.items() if tile == "S"}

    # Precompute the nearest shelter for each position in the grid using BFS.
    nearest = {shelter: 0 for shelter in shelters}
    pending = deque(shelters)
    while pending:
        position = pending.popleft()
        for neighbor in neighbors(position, paths):
            if neighbor not in nearest:
                nearest[neighbor] = nearest[position] + 1
                pending.append(neighbor)

    def estimate(state: tuple) -> int | float:
        """Estimate the minimum number of steps required to reach a shelter from the current state.
        (this is the amount of steps the robot that is furthest has to take)"""
        return max(nearest.get(position, math.inf) for position in state)

    def move(state: tuple, dr: int, dc: int) -> tuple:
        """Move all robots in the given direction, if possible, and return the new state."""
        occupied = set(state)
        for position in sorted(state, key=lambda pos: pos[0] * dr + pos[1] * dc, reverse=True):
            destination = (position[0] + dr, position[1] + dc)
            if destination in paths and destination not in occupied:
                occupied.remove(position)
                occupied.add(destination)
        return tuple(sorted(occupied))

    best = {robots: 0}
    queue = [(estimate(robots), 0, robots)]
    while queue:
        _, steps, state = heappop(queue)

        # If we have already found a better way to reach this state, skip it
        if steps != best[state]:
            continue

        # All robots are in shelters
        if all(position in shelters for position in state):
            return steps

        # Try moving in all four directions
        for dr, dc in DIRS_4:
            next_state = move(state, dr, dc)
            next_steps = steps + 1
            if next_steps < best.get(next_state, math.inf):
                best[next_state] = next_steps
                heappush(queue, (next_steps + estimate(next_state), next_steps, next_state))

    return -1


def solve(puzzle_input: str) -> tuple[str, str]:
    """Return (part1_answer, part2_answer)."""

    # Part 1
    part1 = str(math.prod(minimum_instructions(region) for region in sections(puzzle_input)))

    # Part 2
    part2 = str(math.prod(minimum_broadcast_instructions(region) for region in sections(puzzle_input)))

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
