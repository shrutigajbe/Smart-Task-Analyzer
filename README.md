📝 Smart Task Analyzer

![Build Status](https://img.shields.io/badge/build-passing-brightgreen?style=flat-square)
![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Python](https://img.shields.io/badge/python-3.8+-blue.svg)
![Django](https://img.shields.io/badge/django-4.2+-green.svg)
![JavaScript](https://img.shields.io/badge/javascript-ES6%2B-yellow.svg)
![CSS](https://img.shields.io/badge/css-3-blue.svg)


An intelligent system that analyzes, scores, and prioritizes your tasks based on urgency, importance, dependencies, and estimated effort.

🚀 Overview

Smart Task Analyzer lets you manage tasks smarter using AI-inspired scoring logic.
It supports:

Adding tasks one-by-one

Uploading bulk tasks as JSON

Automatic scoring algorithm

Finding top priority tasks

Detecting cyclic dependencies

Clean, responsive user-friendly UI

Django backend + vanilla JavaScript frontend

✨ Features

✔ Intelligent task scoring
✔ Dependency cycle detection
✔ Bulk JSON import
✔ Score-based sorting
✔ Warnings for loops
✔ Simple UI — no frameworks
✔ REST API backend
✔ Frontend sorting (Low → High score)

📦 Project Structure

Smart-Task-Analyzer/
│
├── backend/
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
│
├── tasks/
│   ├── models.py
│   ├── serializer.py
│   ├── scoring.py
│   ├── views.py
│   ├── urls.py
│   ├── embedder.py
│   ├── faiss_index.py
│   ├── rag_pipeline.py
│   └── dataset_loader.py
│
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
│
├── db.sqlite3
├── manage.py
└── README.md

⚙️ Tech Stack
Backend

--Django REST Framework

--Python

Frontend

--HTML

--CSS

--JavaScript

🔧 Setup Instructions

1️⃣ Clone the project
git clone <your_repo_url>
cd Smart-Task-Analyzer

2️⃣ Create & activate virtual environment
python -m venv env
env\Scripts\activate     # Windows

3️⃣ Install dependencies
pip install -r requirements.txt

4️⃣ Apply migrations (if needed)
python manage.py migrate

5️⃣ Run backend server
python manage.py runserver

Backend runs at:
➡ http://127.0.0.1:8000/

6️⃣ Open Frontend
Double-click frontend/index.html or open it through VS Code Live Server.

1️⃣ Algorithm Explanation

The scoring algorithm is designed to determine the priority of a task by intelligently balancing urgency, importance, effort, and dependency structure. The goal is to help users understand which tasks matter the most right now rather than simply sorting by a single factor like due date.

1. Urgency Calculation

Urgency is based on how soon a task is due. The closer the due date, the higher the urgency score.

Tasks due today or tomorrow get a high urgency boost.

Overdue tasks receive an even higher boost to reflect immediate attention.

Tasks far in the future get a low urgency weight.

This ensures users cannot ignore deadlines easily and overdue tasks get elevated to the top.

2. Importance Factor

Importance is a user-defined score from 1–10 describing how critical the task is.
Importance is weighted heavily in the score because a low-effort but unimportant task should not rank higher than a highly important task.

Example:
A task with importance 10 always carries more weight than a task with importance 3, even if the latter has an earlier due date or lower effort.

3. Effort Penalty

Tasks with high estimated hours are penalized.
This supports the “quick wins” strategy: low-effort tasks rise in priority.

Effort penalty helps users avoid procrastination by knocking out smaller tasks first.

4. Dependencies

If a task is blocking another task, completing it becomes more valuable.
The algorithm checks:

How many tasks depend on this task

Whether the dependency structure contains loops

If a dependency cycle is detected (A depends on B and B depends on A), the system flags a warning. Cyclic tasks still receive scores but also inform users that these tasks require restructuring.

5. Final Score Formula (Simplified)
score =
    (importance * 50)
    + urgency_score
    - (estimated_hours * 5)
    + dependency_bonus

This formula balances all the key factors.
The weights (50 and 5) were chosen so that importance and urgency dominate the calculation, while effort and dependencies fine-tune the result.

6. Why This Approach Works

This algorithm achieves a strong balance between:

Long-term value (importance)

Short-term deadlines (urgency)

Energy management (effort)

Workflow constraints (dependencies)

This makes the scoring system useful across different types of workloads — academic tasks, company deadlines, team planning, or personal productivity.

2️⃣ Design Decisions

🏗 Design Decisions

- Simple, readable architecture:
Tasks are separated into logical modules (scoring.py, views.py, serializer.py) to keep logic modular and testable.

- Backend-first approach:
I built the scoring algorithm before the UI to ensure business logic was stable.

- Explicit weighting system:
I avoided dynamic weights due to time constraints; fixed weights make the algorithm predictable.

- Vanilla JS for frontend:
I used plain JavaScript instead of React to stay within assignment requirements and ensure no setup overhead.

- Minimal dependency usage:
Since the project must run easily on evaluator machines, database + Django + DRF were kept simple.

- Error handling:
API returns clear JSON messages for missing fields, invalid dates, or dependency loops.

- User experience:
Chose a clean UI without frameworks so the evaluator can instantly understand how the system works.

⏳ Time Breakdown

| Task                              | Time   |
| --------------------------------- | ------ |
| Designing scoring logic           | 45 min |
| Building Django APIs              | 45 min |
| Adding dependency cycle detection | 20 min |
| Frontend UI (HTML+CSS+JS)         | 40 min |
| API integration                   | 20 min |
| Testing + debugging               | 30 min |
| Writing README                    | 15 min |

 Total- 3.5hrs

📌 Assumptions

Users will provide valid date formats (YYYY-MM-DD).

Importance scores are always between 1–10.

Dependencies reference existing tasks by title (for simplicity).

Scoring weights do not need a settings panel due to assignment time limit.

No user authentication is required.

🧠 API Endpoints
POST /api/tasks/analyze/

Analyze + score tasks.

GET /api/tasks/suggest/

Returns top suggested tasks sorted by score.

🧮 Scoring Logic

Your scoring algorithm considers:
Score =
  (importance * 50)
  + urgency_score
  - (estimated_hours * 5)
  ± dependency_effect

🔄 Detects cyclic dependencies
⚠ Adds warning messages

🖼 UI Screenshot
![alt text](image.png)
![alt text](image-1.png)

🛠 Future Enhancements

User login & profiles

Export tasks to CSV / Excel

Interactive dashboard

Drag & drop task manager

Dark mode

🤝 Contributing

Pull requests are welcome!
For major changes, please open an issue first.

📜 License

MIT License © 2025


