# 🗓️ Timetable Matrix — Conflict-Free School Timetable Generator

Create complete school timetables in under a minute—no installation, no sign-up. Just open `index.html` and start scheduling.

---

## ⚡ 1-Minute Demo & Overview

```
1. Open index.html in any browser
2. Select a quick-start template (e.g., High School)
3. Click "🗓️ Generate Timetables"
```

| School Setup | Generated Schedules |
|---|---|
| Configure Classes & Teachers | ⚡ Instant conflict-free timetables |
| Lock specific periods / days | 🖨️ Print & CSV Export ready |

---

## 💾 Headline Feature: Save & Load Projects

Turn the generator from a demo into your daily scheduling tool:

- **💾 Save Project**: Export your entire setup—classes, subjects, teacher limits, locked periods, and exclusions—to a portable `.json` project file.
- **📂 Load Project**: Re-upload anytime to make mid-year adjustments or start next term's schedule in seconds.
- **↩ Undo / Redo**: Complete 50-step action history (`Ctrl+Z` / `Ctrl+Y`) for effortless fine-tuning.

---

## 👨‍🏫 Teacher Availability & Restriction System

Scheduling in the real world is constrained by teacher availability. Timetable Matrix provides robust restriction rules:

- **📌 Lock Subject / Teacher to Period**: E.g. *"Mr. Davis must teach Physics on Monday P1"*.
- **🚫 Restrict Subject / Teacher from Period**: E.g. *"Teacher A is unavailable Wednesday morning (P1–P3)"*.
- **🛑 Restrict Subject / Teacher from Class**: E.g. *"Teacher B does not teach Grade 9C"*.
- **⚡ Conflict-Free Guarantee**: No teacher or subject is ever double-booked across two different classes at the same day and period.

---

## 🚀 Quick Start Templates

| Preset | Classes | Subjects / Teachers | Days | Periods / Day |
|---|---|---|---|---|
| 🏫 High School | 5 | 8 | 5 | 6 |
| 🎓 University | 4 | 6 | 5 | 5 |
| 📚 Primary School | 3 | 6 | 5 | 6 |
| 🎯 Coaching Centre | 6 | 4 | 6 | 4 |
| 📝 Exam Schedule | 10 | 5 | 2 | 5 |

---

## 🖥️ Key Features

- **⚡ Instant Constraint Solver**: Sub-millisecond solving engine powered by CSP algorithms.
- **📊 Multi-Format CSV Exports**: Export all classes side-by-side, tall stacked format, or single class files.
- **🖨️ Print & PDF Ready**: Dedicated `@media print` layout styled for clean A4 Landscape printing.
- **🔍 Timetable Enlargement**: Click any grade's card or the `🔍` button to open a full-screen enlarged view.
- **🔍 Conflict Diagnostics**: Human-readable explanations pinpointing exact constraint deficits if a setup is impossible.

---

## 📁 Project Structure

```
Time Table/
├── index.html        # Interactive Web Application & In-Browser CSP Engine
├── style.css         # Modern Design System, Animations & Print Layout
├── solver.py         # Python Optimization Engine (CP-SAT + Backtracking)
└── README.md         # Documentation & User Guide
```

---

## 🐍 Python Engine (`solver.py`)

For automated pipeline integration or CLI usage:

```python
from solver import TimetableSolver

# Initialize: 3 classes, 5 days, 6 periods, 6 subjects
solver = TimetableSolver(n=3, a=5, b=6, m=6)

# Set names & constraints
solver.set_class_name(0, "Grade 9A")
solver.set_subject_name(1, "Mathematics")
solver.lock_subject_to_period(class_idx=0, day=0, period=0, subject_id=1)

# Solve
solution = solver.solve()
if solution:
    solver.export_csv_horizontal(solution, "timetables.csv")
```

---

## 📜 License

MIT License — free for educational and commercial use.
