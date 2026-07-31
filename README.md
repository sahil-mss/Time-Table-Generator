# 🗓️ Timetable Matrix — Conflict-Free School Timetable Generator

Create complete school timetables in under a minute—no installation, no sign-up. Just open `index.html` and generate.

---

## ⚡ Integrated Progressive Workflow

```
Step 1: School Setup    ➜    Step 2: Subjects & Generate
(Classes, Days, Periods)       (Subjects, Auto-balance, Summary & 1-Click Engine)
```

1. **Step 1 (Setup)**: Choose a template preset (e.g., *High School*, *University*) or configure custom class sections, days, and periods.
2. **Step 2 (Subjects & Generate)**:
   - Customize weekly hours or click **Auto-balance hours**.
   - Add new subjects with smart automatic naming (*Art & Design*, *PE*, *Music*).
   - Review live feasibility metrics on the summary card.
   - Click the hero **Generate Timetable** button to launch the CSP solver with animated flying chips springing directly from subject swatches into the grid.

---

## 🖥️ UI/UX Highlights

- **🧙‍♂️ Integrated 2-Step Wizard**: Clean navigation (`① Setup → ② Subjects & Generate`).
- **⚡ Hero Generate Button**: Full-width glowing CTA right inside the Subjects panel and header.
- **🎯 Dynamic Flying Chips**: Elements launch directly from the visible subject swatches on the left panel straight into their matrix cells.
- **🏷️ Persistent Preset Selection**: Selected templates stay displayed in the dropdown when switching steps.
- **🛑 Smart Validation**: If period-hours or subject counts are insufficient, the solver gracefully keeps you on the Subjects page with actionable fix suggestions.
- **📊 Post-Generation Stats Chips**: Instant metrics after solving: *Classes*, *Subjects*, *Periods*, *Conflicts*, and *Solve Time*.
- **⚙️ Settings Toolbar**: Header dropdown housing *Undo*, *Redo*, *Flight Animations toggle*, *Save/Load*, *Print*, and *Shortcuts*.
- **💾 Google Docs-Style Autosave**: Transient `✓ Saved` indicator updates silently every 5 seconds.
- **⌨️ Keyboard Shortcuts (`?`)**: Press `?` anytime to open shortcut keys (`Ctrl+G` Generate, `Ctrl+Z` Undo, `Ctrl+Y` Redo, `Ctrl+S` Save, `Ctrl+O` Load, `Ctrl+P` Print).

---

## 👨‍🏫 Teacher Availability & Restriction Rules

Scheduling in the real world is constrained by teacher availability. Timetable Matrix provides robust restriction rules:

- **📌 Lock Subject / Teacher to Period**: Click any cell to lock a teacher/subject (e.g., *"Mr. Davis must teach Physics on Monday P1"*).
- **🚫 Restrict Subject / Teacher from Period**: Exclude a teacher from specific time slots.
- **🛑 Restrict Subject / Teacher from Class**: Prevent a subject/teacher from being assigned to a specific grade section.
- **⚡ Conflict-Free Guarantee**: No teacher or subject is ever double-booked across two different classes in the same period.

> **Note on Multiple Teachers per Subject**:
> The engine models teacher constraints via subject slots (one subject/teacher ID per scheduled period slot). If your school has multiple teachers for the same subject (e.g. *Math - Mr. Smith* and *Math - Ms. Davis*), create them as separate subject entries (e.g. `Math (Smith)` and `Math (Davis)`). This allows independent tracking and conflict-free teacher scheduling across classes.

---

## 🚀 Quick-Start Templates

| Template | Classes / Sections | Subjects / Teachers | Days / Week | Periods / Day |
|---|---|---|---|---|
| 🏫 High School | 5 | 8 | 5 | 6 |
| 🎓 University | 4 | 6 | 5 | 5 |
| 📚 Primary School | 3 | 6 | 5 | 6 |
| 🎯 Coaching Centre | 6 | 4 | 6 | 4 |
| 📝 Exam Schedule | 10 | 5 | 2 | 5 |

---

## 📊 Export & Output Options

- **📥 Multi-Format CSV Exports**: Export all classes in a side-by-side wide grid, tall stacked format, or individual files per section.
- **🖨️ Print & PDF Ready**: Tailored `@media print` layout styled for clean A4 Landscape printing.
- **🔍 Full-Screen Timetable View**: Click any class card or the `⤢` button to inspect in enlarged modal view.

---

## 📁 Project Structure

```
Time Table/
├── index.html        # Interactive Web App & In-Browser CSP Engine
├── style.css         # Modern Design System, Animations & Print Layout
├── solver.py         # Python Optimization Engine (CP-SAT + Backtracking)
└── README.md         # Documentation & User Guide
```

---

## 🐍 Python Engine (`solver.py`)

For automated backend pipelines or CLI usage:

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
