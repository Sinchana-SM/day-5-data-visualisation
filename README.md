# Day 5 — Data Visualisation (Matplotlib & Seaborn)

## Objective
Practice data exploration and create clear visualizations using Matplotlib and Seaborn.

## Project structure
```text
data_visualisation/
├── data/
│   └── dataset.csv
├── outputs/
├── tests/
│   └── test_visualisation.py
├── visualisation.py
└── requirements.txt
```

## Important dataset note
`data/dataset.csv` is a small sample student-performance dataset so the project runs immediately.
If your mentor supplied a specific dataset, replace this CSV and update the required column names
in `visualisation.py` and its tests to match that dataset. Do not submit sample data as mentor-provided data.

## Setup (Git Bash)
```bash
python -m venv venv
source venv/Scripts/activate
pip install -r requirements.txt
```

## Run the visualizations
```bash
python visualisation.py
```
Five PNG charts are saved in `outputs/`.

## Run tests
```bash
python -m pytest -v
```

## Visualizations included
1. Matplotlib line plot — previous and final scores by student.
2. Matplotlib bar chart — average final score by gender.
3. Seaborn histogram — final-score distribution.
4. Seaborn heatmap — correlations between numeric variables.
5. Seaborn box plot — final-score distribution by gender.

## Before pushing to GitHub
- Use your assigned mentor-provided dataset if there is one.
- Review each chart and write observations based on the actual dataset.
- Confirm tests pass.
- Do not commit the virtual environment (`venv/`) or unnecessary generated files.
