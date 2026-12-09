"""
Day 09 - Peaceful Parlor
Year: 2026

Deduce damaged PCB trace shapes, then complete a single closed loop.
"""

# Shared helpers (solutions/aoc_utils.py), loaded automatically on the site.
from aoc_utils import add, parse_grid
from z3 import Bool, BoolRef, BoolVal, Or, PbEq, Solver, sat

steps = (("U", (-1, 0)), ("R", (0, 1)), ("D", (1, 0)), ("L", (0, -1)))
delta_by_dir = {direction: delta for direction, delta in steps}
opposite = {"U": "D", "D": "U", "L": "R", "R": "L"}

shape_dirs = {
    "|": {"U", "D"},
    "-": {"L", "R"},
    "F": {"D", "R"},
    "7": {"D", "L"},
    "L": {"U", "R"},
    "J": {"U", "L"},
}

base_cost = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}

def assignment_cost(assignment: dict[tuple[int, int], str]) -> int:
    total = 0
    for (r, c), shape in assignment.items():
        position_factor = 1 + r + 1000 * c
        total += base_cost[shape] * position_factor
    return total

def can_connect_from(candidates: dict[tuple[int, int], set[str]], pos: tuple[int, int], needed_dir: str) -> bool:
    """Check if any of the candidate shapes at pos can connect in the needed_dir direction."""
    neighbor_shapes = candidates.get(pos)
    return bool(neighbor_shapes) and any(needed_dir in shape_dirs[shape] for shape in neighbor_shapes)

def is_shape_valid(candidates: dict[tuple[int, int], set[str]], pos: tuple[int, int], shape: str) -> bool:
    """Check if the given shape at pos can connect to all its neighbors."""
    connects = shape_dirs[shape]
    for direction, delta in steps:
        next_pos = add(pos, delta)
        neighbor_dir = opposite[direction]

        if direction in connects:
            if not can_connect_from(candidates, next_pos, neighbor_dir):
                return False
        else:
            neighbor_shapes = candidates.get(next_pos)
            if neighbor_shapes and all(neighbor_dir in shape_dirs[s] for s in neighbor_shapes):
                return False
    return True

def propagate(candidates: dict[tuple[int, int], set[str]]) -> bool:
    """Propagate constraints through the candidates until no more changes can be made."""
    changed = True
    while changed:
        changed = False
        for pos, pos_options in candidates.items():
            valid_options = {shape for shape in pos_options if is_shape_valid(candidates, pos, shape)}
            if not valid_options:
                return False
            if valid_options != pos_options:
                candidates[pos] = valid_options
                changed = True
    return True

def solve(puzzle_input: str) -> tuple[str, str]:
    """Return (part1_answer, part2_answer)."""
    grid = parse_grid(puzzle_input)

    initial_candidates: dict[tuple[int, int], set[str]] = {}
    for pos, ch in grid.items():
        if ch != "#":
            initial_candidates[pos] = set(shape_dirs) if ch == "." else {ch}

    part1_candidates = {pos: set(options) for pos, options in initial_candidates.items()}
    propagate(part1_candidates)
    part1_assignment = {pos: next(iter(options)) for pos, options in part1_candidates.items() if len(options) == 1}

    part2_candidates = {pos: set(options) for pos, options in part1_candidates.items()}
    part2_assignment: dict[tuple[int, int], str] | None = None

    solver = Solver()
    vars_by_pos_shape: dict[tuple[tuple[int, int], str], BoolRef] = {}

    for pos, options in part2_candidates.items():
        shape_vars = []
        for shape in sorted(options):
            var = Bool(f"s_{pos[0]}_{pos[1]}_{shape}")
            vars_by_pos_shape[(pos, shape)] = var
            shape_vars.append(var)

        solver.add(PbEq([(var, 1) for var in shape_vars], 1))

    conn_expr: dict[tuple[tuple[int, int], str], BoolRef] = {}
    for pos, options in part2_candidates.items():
        for direction, _ in steps:
            dir_vars = [vars_by_pos_shape[(pos, shape)] for shape in options if direction in shape_dirs[shape]]
            conn_expr[(pos, direction)] = Or(dir_vars) if dir_vars else BoolVal(False)

    for pos in part2_candidates:
        for direction, delta in steps:
            next_pos = add(pos, delta)
            has_edge = conn_expr[(pos, direction)]
            if next_pos not in part2_candidates:
                solver.add(has_edge == BoolVal(False))
            else:
                solver.add(has_edge == conn_expr[(next_pos, opposite[direction])])

    def model_assignment() -> dict[tuple[int, int], str]:
        """Extract the assignment from the current model (this is a solution, not always the one we want yet)."""
        model = solver.model()
        assigned: dict[tuple[int, int], str] = {}
        for pos, options in part2_candidates.items():
            assigned[pos] = next(
                shape for shape in options if model.eval(vars_by_pos_shape[(pos, shape)], model_completion=True)
            )
        return assigned

    def components(assignment: dict[tuple[int, int], str]) -> list[set[tuple[int, int]]]:
        """Find connected components of the assignment using DFS.
        For a solution to be valid, there should be exactly one component."""
        seen: set[tuple[int, int]] = set()
        groups: list[set[tuple[int, int]]] = []

        # Find connected components of the assignment using DFS
        for start in assignment:
            if start in seen:
                continue
            group = {start}
            seen.add(start)
            stack = [start]
            while stack:
                pos = stack.pop()
                for direction in shape_dirs[assignment[pos]]:
                    next_pos = add(pos, delta_by_dir[direction])
                    if next_pos not in seen:
                        seen.add(next_pos)
                        group.add(next_pos)
                        stack.append(next_pos)
            groups.append(group)

        return groups

    # Find a valid assignment with exactly one connected component by just attempting to find a solution and
    # checking the number of components. If there are multiple components, we add constraints to force at least
    # one connection between them and try again.
    while solver.check() == sat:
        candidate_assignment = model_assignment()
        groups = components(candidate_assignment)

        # If there's only one connected component, we have a valid solution for part 2.
        if len(groups) == 1:
            part2_assignment = candidate_assignment
            break

        # If there are multiple components, we add constraints.
        for group in groups:
            cuts = []
            for pos in group:
                for direction, delta in steps:
                    next_pos = add(pos, delta)
                    if next_pos in part2_candidates and next_pos not in group:
                        cuts.append(conn_expr[(pos, direction)])
            solver.add(Or(cuts))

    # Part 1
    part1 = str(assignment_cost(part1_assignment))

    # Part 2
    part2 = str(assignment_cost(part2_assignment))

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
