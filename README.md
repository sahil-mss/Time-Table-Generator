# 🗓️ Time Table Generator — Optimal Array Constraint Solver

An intelligent, dual-engine timetable generator and constraint solver that distributes elements (subjects, teachers, courses, or events) across multiple conflict-free timetables/grids. Built with a Python optimization engine (OR-Tools CP-SAT + Heuristic CSP) and a standalone interactive web application.

---

## 📌 Features & Highlights

- **⚡ Sub-Millisecond CSP Solver**: Fast constraint satisfaction algorithm capable of generating balanced schedules instantly.
- **🧠 Dual-Engine Solver Strategy (Python)**:
  - **Google OR-Tools CP-SAT**: Industrial-grade constraint programming solver for large grids and complex constraints.
  - **Heuristic Backtracking CSP**: Lightweight fallback solver with zero external dependencies.
- **🌐 Interactive Web Application (`index.html`)**:
  - Full client-side execution — no backend required.
  - **Golden Ratio ($\phi \approx 1.618$) Design System**: Built with modern CSS custom properties, glassmorphism, responsive grid layout, and fluid animations.
  - **Dark / Light Theme Toggle**: Persistent theme switching with system preference auto-detection.
- **📌 Interactive Pinning & Banning**:
  - **Pin / Fix**: Lock specific elements to exact cell locations $(i, j)$ in specific timetables.
  - **Ban from Cell**: Disallow elements from appearing in specific cells $(i, j)$.
  - **Ban from Array**: Exclude elements entirely from a specific schedule.
- **🎨 Interactive Visual Highlighting**: Hover over any element in the web UI to highlight all occurrences across all timetable grids simultaneously.
- **⚡ Automatic Frequency Regulation**: Automatically balances target frequencies across elements to fill the total available grid capacity ($N \times A \times B$).
- **📊 Multi-Format CSV Exports**: Export generated timetables as Horizontal CSV, Vertical CSV, or individual per-schedule CSV files.

---

## 🧮 Mathematical & Constraint Model

The solver models the timetable problem as a **Constraint Satisfaction Problem (CSP)** over $N$ arrays (schedules) of dimensions $A \times B$ ($A$ rows, $B$ columns) containing $M$ distinct elements $\{1, 2, \dots, M\}$.

### 1. Position Uniqueness Constraint (Spatial Conflict-Free)
No two schedules $k_1 \neq k_2$ can assign the same element $e$ to the same cell coordinate $(i, j)$:
$$\forall i \in \{0 \dots A-1\}, \forall j \in \{0 \dots B-1\}, \forall k_1 \ne k_2 : \quad \text{arr}[k_1][i][j] \ne \text{arr}[k_2][i][j]$$

> **Pigeonhole Principle Requirement**:
> To guarantee spatial uniqueness at every cell $(i, j)$ across $N$ arrays, the number of distinct elements $M$ must satisfy:
> $$M \ge N$$

### 2. Frequency & Capacity Constraint
The total slots across all schedules is:
$$\text{Total Slots} = N \times A \times B$$
Each element $e$ is allocated a target occurrence frequency $F(e)$ such that:
$$\sum_{e=1}^{M} F(e) = \text{Total Slots}$$

**Auto-Regulation Algorithm**:
When target frequencies are auto-regulated, base frequency and remaining extra slots are calculated via division:
$$\text{base} = \lfloor \frac{\text{Total Slots}}{M} \rfloor, \quad \text{rem} = \text{Total Slots} \pmod M$$
$$F(e) = \begin{cases} \text{base} + 1 & \text{if } e \le \text{rem} \\ \text{base} & \text{otherwise} \end{cases}$$

### 3. User Hard Constraints (Fix & Ban Rules)
- **Fixed Placement**: $\text{arr}[k][i][j] = e$
- **Cell Exclusion**: $\text{arr}[k][i][j] \ne e$
- **Array Exclusion**: $\forall i, j: \text{arr}[k][i][j] \ne e$

### 4. Spatial Even Distribution & Adjacency Penalties
To prevent repetitive clustering (e.g., placing the same subject in consecutive hours), candidates during backtracking are scored according to remaining global frequency, current array occurrences, and adjacency penalties:
$$\text{Score}(e) = 10 \cdot \text{remaining}[e] - 15 \cdot \text{array\_count}[k][e] - \text{Penalty}_{\text{adjacent}}(e)$$
$$\text{Penalty}_{\text{adjacent}}(e) = 20 \cdot \mathbb{I}(\text{cell}_{i-1,j} == e) + 20 \cdot \mathbb{I}(\text{cell}_{i,j-1} == e)$$

---

## 📁 Project Structure

```
Time Table/
├── index.html        # Interactive Web Application & In-Browser JS CSP Engine
├── solver.py         # Python Constraint Solver Engine (CP-SAT + Backtracking)
└── README.md         # Documentation & System Guide
```

---

## 💻 Code Architecture & Workings

### 1. Python Engine (`solver.py`)

The [`solver.py`](file:///d:/Projects/Time%20Table/solver.py) file defines the `ArrayConstraintSolver` class:

- `__init__(n, a, b, m, max_steps)`: Initializes grid dimensions, auto-regulates target frequencies, and sets up constraint storage dicts.
- `auto_regulate()`: Evenly spreads total grid slots across all $M$ elements.
- `set_fixed_position()`, `ban_element_from_cell()`, `ban_element_from_array()`: API methods for setting user constraints.
- `solve()`: Primary solving entrypoint.
  - Validates $M \ge N$ and frequency totals.
  - Attempts to import Google OR-Tools (`ortools.sat.python.cp_model`). If available, executes `_solve_cpsat()`.
  - Otherwise, gracefully falls back to `_solve_backtracking()`.
- `_solve_cpsat()`:
  - Constructs integer variables $g_{k,i,j} \in [1, M]$.
  - Enforces `model.AddAllDifferent(...)` across arrays for every cell $(i, j)$.
  - Uses reified boolean indicators (`BoolVar`) to enforce element frequency caps $\sum \text{ind}_{k,i,j,e} \le F(e)$.
  - Solves using multi-threaded CP-SAT engine (`num_search_workers = 8`, time limit 10s).
- `_solve_backtracking()`:
  - Recursive backtracking search with candidate ordering based on remaining frequency and spatial penalties.
  - Dynamically adjusts Python's recursion limit (`sys.setrecursionlimit`) safely restoring it in a `finally` block.
  - Includes a step counter limit (`max_steps = 50_000`) to safeguard against infinite loops on unsolvable configurations.
- `export_csv_horizontal()`, `export_csv_vertical()`: Formats and exports the 3D solution tensor $[N][A][B]$ into CSV files.

### 2. Web Application (`index.html`)

The [`index.html`](file:///d:/Projects/Time%20Table/index.html) file contains the full web front-end:

- **CSS Design Tokens**: Structured around golden-ratio spacing (`--phi: 1.618`), curated dark/light color palettes, and glassmorphism styling.
- **JavaScript `EvenCSPSolver` Class**: In-browser implementation of the heuristic CSP solver algorithm.
- **DOM State Management**: Reactive UI updating element list inputs, real-time total slot calculations, validation badges, toast notifications, and interactive modals.
- **Hover Cross-Highlighting**: Uses efficient DOM event delegation (`mouseover`/`mouseleave`) to dynamically highlight matching elements across all rendered timetable matrix tables simultaneously.
- **CSV Generator**: Constructs CSV data in-memory and triggers client-side file downloads using `Blob` objects and `URL.createObjectURL`.

---

## 🚀 Usage Guide

### Option 1: Using the Web Application

1. Open [`index.html`](file:///d:/Projects/Time%20Table/index.html) directly in any modern web browser (Chrome, Firefox, Edge, Safari).
2. Set the desired parameters:
   - **Arrays ($N$)**: Number of schedules/classes (e.g., 3).
   - **Elements ($M$)**: Number of distinct subjects/teachers (e.g., 6).
   - **Rows ($A$)**: Rows per grid (e.g., 2).
   - **Cols ($B$)**: Columns per grid (e.g., 3).
3. Adjust element names and target frequencies or click **⚡ Auto-regulate frequencies**.
4. Click **🗓️ Generate Timetable**.
5. **Interactive Pinning & Exclusion**:
   - Click any cell in the generated matrix to bring up the **Fix/Ban Modal**.
   - Pin an element to the cell, ban an element from the cell, or ban an element from the array.
   - Click **🗓️ Generate Timetable** to re-solve with the new rules applied.
6. Click **📥 Export CSV** to download schedules in your preferred layout.

---

### Option 2: Using the Python Engine

#### Prerequisites & Installation (Optional)

`solver.py` runs out of the box using standard Python 3. For optimal performance on large grids, install Google OR-Tools:

```bash
pip install ortools
```

#### Running the Script

Run the main python script directly:

```bash
python solver.py
```

#### Python Example Usage

```python
from solver import ArrayConstraintSolver

# Initialize solver: 3 schedules, 2 rows, 3 columns, 6 elements
solver = ArrayConstraintSolver(n=3, a=2, b=3, m=6)

# Set custom names
solver.set_element_name(1, "Math")
solver.set_element_name(2, "Physics")
solver.set_array_name(0, "Class 10-A")

# Set hard constraints (Pin Math to Class 10-A, Row 0, Col 0)
solver.set_fixed_position(grid_idx=0, row=0, col=0, element=1)

# Solve
solution = solver.solve()

if solution:
    # Export to CSV
    solver.export_csv_horizontal(solution, "timetable_horizontal.csv")
    solver.export_csv_vertical(solution, "timetable_vertical.csv")
```

---

## 📊 CSV Export Formats

1. **Horizontal CSV**: Displays all $N$ schedule grids side by side in parallel columns, ideal for comparative viewing in spreadsheet applications like Microsoft Excel or Google Sheets.
2. **Vertical CSV**: Stacks schedules vertically, separated by headers.
3. **Individual Files**: Exports each schedule as an independent `.csv` file (e.g., `array_1.csv`, `array_2.csv`).

---

## 📜 License

This project is open-source and available under the standard MIT License.
