"""
Day 06 - Obscured Airfield
Year: 2026

Find the center light and flip the grid until we get the target coordinates.
"""

# Common imports: remove the unused ones before publishing.
from collections import deque

# Shared helpers (solutions/aoc_utils.py), loaded automatically on the site.
from aoc_utils import bfs_distances, lines


def solve(puzzle_input: str) -> tuple[str, str]:
    """Return (part1_answer, part2_answer)."""
    rows = lines(puzzle_input)
    lights: dict[int, set[int]] = {}
    for row in rows:
        light, connected = row.split("-")
        lights.setdefault(int(light), set())
        for neighbor_id in map(int, connected.split(",")):
            lights[int(light)].add(neighbor_id)
            if neighbor_id not in lights:
                lights[neighbor_id] = set()
            lights[neighbor_id].add(int(light))

    corners = [light for light, neighbors in lights.items() if len(neighbors) == 2]

    # BFS to find the last light in the network which is the middle, as far
    # away from the corners as possible.
    queue = deque(corners)
    seen = set(queue)
    while queue:
        light = queue.popleft()
        for neighbor in lights[light]:
            if neighbor not in seen:
                seen.add(neighbor)
                queue.append(neighbor)

    part1 = str(light)

    # Part 2
    # Take two corners (not the diagonal ones)
    top_left = corners[0]
    dist_top_left = bfs_distances(top_left, lights.__getitem__)

    side = max(dist_top_left.values()) // 2

    top_right = next(corner for corner in corners if dist_top_left[corner] == side)
    dist_top_right = bfs_distances(top_right, lights.__getitem__)

    # Determine coordinates of each light
    grid = {}
    for light in lights:
        x = (dist_top_left[light] - dist_top_right[light] + side) // 2
        grid[light] = (x, dist_top_left[light] - x)

    targets = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
    part2 = ""

    for swap in (False, True):
        for sign_x in (1, -1):
            for sign_y in (1, -1):

                # Get grid in loop's orientation
                oriented_grid = {}
                for light, (x, y) in grid.items():
                    if swap:
                        x, y = y, x
                    oriented_grid[light] = (sign_x * x, sign_y * y)

                # Translate grid to match light[1]
                x1, y1 = oriented_grid[1]
                dx = targets[1][0] - x1
                dy = targets[1][1] - y1
                placed_grid = {
                    light: (x + dx, y + dy)
                    for light, (x, y) in oriented_grid.items()
                }

                # check if all target lights match, then take light[2026]
                if all(placed_grid[light] == target for light, target in targets.items()):
                    part2 = f"{placed_grid[2026][0]},{placed_grid[2026][1]}"
                    break
            if part2:
                break
        if part2:
            break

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
