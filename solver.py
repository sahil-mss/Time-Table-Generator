"""
Time Table Generator — Optimal Array Constraint Solver (Python Edition)
---------------------------------------------------------------------
Distributes M elements evenly across N arrays of size A×B such that:
  - arr[k1][i][j] != arr[k2][i][j]  for any two arrays k1 != k2  (position uniqueness)
  - each element's total occurrence stays within its target frequency
  - fixed / banned placements are respected

Uses OR-Tools CP-SAT when available (best for large grids), otherwise falls
back to a heuristic backtracking search.

    pip install ortools   # optional, for the CP-SAT path
"""

import sys
import csv
from typing import List, Dict, Tuple, Optional, Set


class ArrayConstraintSolver:
    def __init__(self, n: int, a: int, b: int, m: int, max_steps: int = 50_000):
        self.n = n              # number of arrays
        self.a = a              # rows
        self.b = b              # columns
        self.m = m              # distinct elements (1..m)
        self.total_slots = n * a * b
        self.max_steps = max_steps   # backtracking safeguard

        self.target_freq: Dict[int, int] = {}
        self.auto_regulate()

        self.element_names = {e: f"Elem {e}" for e in range(1, m + 1)}
        self.array_names = {k: f"Array {k + 1}" for k in range(n)}

        self.fixed_slots: Dict[Tuple[int, int, int], int] = {}
        self.banned_cell_slots: Dict[Tuple[int, int, int], Set[int]] = {}
        self.banned_array_elements: Dict[int, Set[int]] = {}

    def auto_regulate(self) -> None:
        """Spread total_slots evenly across all M elements."""
        base, rem = divmod(self.total_slots, self.m)
        self.target_freq = {e: base + (1 if e <= rem else 0) for e in range(1, self.m + 1)}

    def set_frequency(self, element: int, count: int) -> None:
        if 1 <= element <= self.m:
            self.target_freq[element] = count

    def set_element_name(self, element: int, name: str) -> None:
        self.element_names[element] = name

    def set_array_name(self, grid_idx: int, name: str) -> None:
        self.array_names[grid_idx] = name

    def set_fixed_position(self, grid_idx: int, row: int, col: int, element: int) -> None:
        self.fixed_slots[(grid_idx, row, col)] = element

    def ban_element_from_cell(self, grid_idx: int, row: int, col: int, element: int) -> None:
        self.banned_cell_slots.setdefault((grid_idx, row, col), set()).add(element)

    def ban_element_from_array(self, grid_idx: int, element: int) -> None:
        self.banned_array_elements.setdefault(grid_idx, set()).add(element)

    def get_frequency_sum(self) -> int:
        return sum(self.target_freq.values())

    # ------------------------------------------------------------------
    def solve(self) -> Optional[List[List[List[int]]]]:
        if self.n > self.m:
            print(f"[IMPOSSIBLE] N = {self.n} arrays but only M = {self.m} distinct elements; "
                  f"position uniqueness requires M >= N.")
            return None

        freq_sum = self.get_frequency_sum()
        if freq_sum < self.total_slots:
            diff = self.total_slots - freq_sum
            print(f"[DEFICIT] Need {diff} more element occurrences to fill "
                  f"grid capacity ({self.total_slots}). Call auto_regulate() to fix.")
            return None

        try:
            from ortools.sat.python import cp_model  # noqa: F401
            return self._solve_cpsat()
        except ImportError:
            print("[INFO] OR-Tools not installed — using the backtracking CSP solver.")
            return self._solve_backtracking()

    # ------------------------------------------------------------------
    def _solve_cpsat(self):
        from ortools.sat.python import cp_model
        model = cp_model.CpModel()

        grid = {
            (k, i, j): model.NewIntVar(1, self.m, f'g_{k}_{i}_{j}')
            for k in range(self.n) for i in range(self.a) for j in range(self.b)
        }

        for (k, i, j), elem in self.fixed_slots.items():
            model.Add(grid[(k, i, j)] == elem)

        for (k, i, j), banned in self.banned_cell_slots.items():
            for elem in banned:
                model.Add(grid[(k, i, j)] != elem)

        for k, banned in self.banned_array_elements.items():
            for elem in banned:
                for i in range(self.a):
                    for j in range(self.b):
                        model.Add(grid[(k, i, j)] != elem)

        # Position uniqueness: no two arrays may share an element at (i, j)
        for i in range(self.a):
            for j in range(self.b):
                model.AddAllDifferent(grid[(k, i, j)] for k in range(self.n))

        # Frequency caps. CP-SAT cannot sum raw "var == e" expressions directly —
        # each occurrence needs an explicit reified boolean indicator.
        for e in range(1, self.m + 1):
            indicators = []
            for key, var in grid.items():
                ind = model.NewBoolVar(f'ind_{key}_{e}')
                model.Add(var == e).OnlyEnforceIf(ind)
                model.Add(var != e).OnlyEnforceIf(ind.Not())
                indicators.append(ind)
            model.Add(sum(indicators) <= self.target_freq[e])

        solver = cp_model.CpSolver()
        solver.parameters.max_time_in_seconds = 10.0
        solver.parameters.num_search_workers = 8

        status = solver.Solve(model)
        if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
            return [[[solver.Value(grid[(k, i, j)]) for j in range(self.b)]
                     for i in range(self.a)] for k in range(self.n)]
        return None

    # ------------------------------------------------------------------
    def _solve_backtracking(self):
        n, a, b, m = self.n, self.a, self.b, self.m
        grid = [[[0] * b for _ in range(a)] for _ in range(n)]
        remaining = dict(self.target_freq)
        array_elem_count = [[0] * (m + 1) for _ in range(n)]

        for (k, i, j), elem in self.fixed_slots.items():
            grid[k][i][j] = elem
            remaining[elem] -= 1
            array_elem_count[k][elem] += 1

        unassigned = [
            (k, i, j) for k in range(n) for i in range(a) for j in range(b)
            if (k, i, j) not in self.fixed_slots
        ]

        def is_valid(k, i, j, e):
            if remaining[e] <= 0:
                return False
            if any(grid[ok][i][j] == e for ok in range(n)):
                return False
            if e in self.banned_cell_slots.get((k, i, j), ()):
                return False
            if e in self.banned_array_elements.get(k, ()):
                return False
            return True

        steps = 0

        def search(idx):
            nonlocal steps
            steps += 1
            if steps > self.max_steps:
                return False
            if idx == len(unassigned):
                return True

            k, i, j = unassigned[idx]
            candidates = []
            for e in range(1, m + 1):
                if not is_valid(k, i, j, e):
                    continue
                penalty = 0
                if i > 0 and grid[k][i - 1][j] == e:
                    penalty += 20
                if j > 0 and grid[k][i][j - 1] == e:
                    penalty += 20
                score = remaining[e] * 10 - array_elem_count[k][e] * 15 - penalty
                candidates.append((score, e))
            candidates.sort(reverse=True)

            for _, elem in candidates:
                grid[k][i][j] = elem
                remaining[elem] -= 1
                array_elem_count[k][elem] += 1

                if search(idx + 1):
                    return True

                grid[k][i][j] = 0
                remaining[elem] += 1
                array_elem_count[k][elem] -= 1

            return False

        # Recursion depth tracks unassigned cell count — raise the limit for
        # large grids rather than risk a RecursionError, then restore it.
        needed_limit = len(unassigned) + 200
        old_limit = sys.getrecursionlimit()
        if needed_limit > old_limit:
            sys.setrecursionlimit(needed_limit)
        try:
            found = search(0)
        finally:
            sys.setrecursionlimit(old_limit)

        return grid if found else None

    # ------------------------------------------------------------------
    def export_csv_horizontal(self, solution: List[List[List[int]]], filepath: str) -> None:
        with open(filepath, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)

            headers = []
            for k in range(self.n):
                headers.append(self.array_names[k])
                headers.extend([""] * (self.b - 1))
                if k < self.n - 1:
                    headers.append("")
            writer.writerow(headers)

            subheaders = []
            for k in range(self.n):
                subheaders.extend(f"Col {j + 1}" for j in range(self.b))
                if k < self.n - 1:
                    subheaders.append("")
            writer.writerow(subheaders)

            for i in range(self.a):
                row = []
                for k in range(self.n):
                    row.extend(self.element_names[solution[k][i][j]] for j in range(self.b))
                    if k < self.n - 1:
                        row.append("")
                writer.writerow(row)
        print(f"[EXPORT] Saved horizontal CSV to: {filepath}")

    def export_csv_vertical(self, solution: List[List[List[int]]], filepath: str) -> None:
        with open(filepath, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            for k in range(self.n):
                writer.writerow([self.array_names[k]])
                for i in range(self.a):
                    writer.writerow(self.element_names[solution[k][i][j]] for j in range(self.b))
                writer.writerow([])
        print(f"[EXPORT] Saved vertical CSV to: {filepath}")


if __name__ == "__main__":
    solver = ArrayConstraintSolver(n=3, a=2, b=3, m=6)
    solution = solver.solve()
    if solution:
        print("Solution found with even spatial distribution.")
        solver.export_csv_horizontal(solution, "timetable_horizontal.csv")