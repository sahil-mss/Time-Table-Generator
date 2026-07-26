# 🗓️ TimetableAI — Generate Conflict-Free School Timetables Instantly

Generate beautiful, balanced school timetables in seconds. Assign subjects, classes, and teaching hours with smart constraint solving — no spreadsheets, no manual juggling.

> **Open `index.html` in any browser. No installation needed.**

---

## ✨ What It Does

A school principal or teacher can:

1. **Choose a preset** (High School, University, Coaching, Exam) — or configure from scratch
2. **Name their classes and subjects** (Grade 9A, Mathematics, Physics...)
3. **Set weekly hours per subject** — or click "Auto-balance"
4. **Click "Generate Timetables"** — done in milliseconds
5. **Fine-tune** by locking subjects to specific periods or restricting from others
6. **Export** to CSV or Print directly

---

## 🚀 Quick Start

### Web App (Recommended)

```
Open index.html in Chrome, Firefox, Edge, or Safari
```

No server, no install, no signup — runs entirely in your browser.

### Quick Start Templates

The app ships with built-in presets that configure everything automatically:

| Preset | Classes | Subjects | Days | Periods |
|---|---|---|---|---|
| 🏫 High School | 5 | 8 | 5 | 6 |
| 🎓 University | 4 | 6 | 5 | 5 |
| 📚 Primary School | 3 | 6 | 5 | 6 |
| 🎯 Coaching Centre | 6 | 4 | 6 | 4 |
| 📝 Exam Schedule | 10 | 5 | 2 | 5 |

---

## 🖥️ Features

### For Teachers & Administrators
- **Preset Templates** — One-click setup for common school types
- **Subject & Class Naming** — Use real names: "Grade 9B", "Mathematics", "Mr. Ahmed"
- **Day/Period Grid Headers** — Mon, Tue, Wed... | P1, P2, P3...
- **Lock a Subject to a Period** — E.g. always put PE on Friday Period 6
- **Restrict a Subject from a Class** — Block certain subjects from specific classes
- **Hover Highlighting** — Hover any period cell to see that subject across all classes
- **🖨️ Print / PDF** — Clean, print-optimised layout (A4 Landscape)
- **📥 CSV Export** — Per-class files, combined wide, or combined tall
- **💾 Save / Load Project** — Save your setup as a `.json` file, reload anytime
- **↩ Undo / Redo** — Full history stack (Ctrl+Z / Ctrl+Y)

### Technical Capabilities
- **Instant Solving** — Sub-millisecond results for typical school configurations
- **Conflict Diagnostics** — Human-readable explanations when no solution exists
- **Flight Animations** — Subjects glide into their positions when timetables generate
- **Motion: OFF mode** — Instant fill with a loading overlay for low-end devices
- **Dark / Light Theme** — Auto-detects system preference, toggleable

---

## 📁 Project Structure

```
TimetableAI/
├── index.html    — Interactive web app (no server required)
├── style.css     — Design system, animations, print styles
├── solver.py     — Python solver engine (optional, for automation/scripts)
└── README.md     — This file
```

---

## 🐍 Python Solver (Optional)

For scripted or automated timetable generation:

```bash
python solver.py          # No dependencies needed
pip install ortools       # Optional: enables faster CP-SAT solver for large grids
```

### Example

```python
from solver import TimetableSolver

# 3 classes, 5 days a week, 6 periods per day, 6 subjects
solver = TimetableSolver(n=3, a=5, b=6, m=6)

# Name everything
solver.set_class_name(0, "Grade 9A")
solver.set_class_name(1, "Grade 9B")
solver.set_class_name(2, "Grade 9C")
solver.set_subject_name(1, "Mathematics")
solver.set_subject_name(2, "Physics")
solver.set_subject_name(3, "Chemistry")
solver.set_subject_name(4, "English")
solver.set_subject_name(5, "History")
solver.set_subject_name(6, "PE")

# Optional: lock Mathematics to Monday Period 1 in Grade 9A
solver.lock_subject_to_period(class_idx=0, day=0, period=0, subject_id=1)

# Generate
solution = solver.solve()
if solution:
    solver.export_csv_horizontal(solution, "all_classes.csv")
```

`ArrayConstraintSolver` is kept as a backward-compatible alias.

---

## 🔧 How It Works

The engine models timetabling as a **Constraint Satisfaction Problem (CSP)**:

- **Conflict-free guarantee**: No two classes get the same subject in the same period — guaranteed mathematically
- **Hour balancing**: Each subject appears exactly as many times as its weekly hours target
- **Lock/Restrict rules**: User-specified hard constraints are applied before solving

Two solver backends:
1. **OR-Tools CP-SAT** *(if installed)* — industrial-grade, ideal for 10+ classes
2. **Heuristic Backtracking** *(built-in)* — zero dependencies, works for most school sizes

<details>
<summary>📐 Mathematical Details (for the curious)</summary>

**Position Uniqueness**: for any two classes k₁ ≠ k₂, day i, period j:
```
arr[k1][i][j] ≠ arr[k2][i][j]
```

This requires the number of subjects M ≥ number of classes N (Pigeonhole Principle).

**Auto-balance formula**:
```
base_hours = floor(total_periods / num_subjects)
extras     = total_periods mod num_subjects
subject e gets base_hours + 1 if e ≤ extras, else base_hours
```

**Candidate scoring** (prevents back-to-back repetition):
```
score(subject) = 10 × remaining_slots
               - 15 × occurrences_in_this_class
               - 20 × (same_as_previous_period ? 1 : 0)
```
</details>

---

## 📊 Export Formats

| Format | Description |
|---|---|
| All classes (wide CSV) | All classes side-by-side, periods as columns |
| All classes (tall CSV) | One class per block, stacked vertically |
| One file per class | Separate CSV per class section |

---

## 📜 License

MIT License — open source, free to use and modify.
