"""
Day 5: Data Visualisation using Matplotlib and Seaborn.

This example uses a small sample student-performance dataset.
Replace data/dataset.csv with the dataset supplied by your mentor, if one was assigned.
Run from this project directory:
    python visualisation.py
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")  # Allows charts to be saved in environments without a display.
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "data" / "dataset.csv"
OUTPUT_DIR = BASE_DIR / "outputs"


def load_data(path: Path = DATA_PATH) -> pd.DataFrame:
    """Load the CSV dataset and validate the expected columns."""
    if not path.exists():
        raise FileNotFoundError(f"Dataset not found: {path}")
    data = pd.read_csv(path)
    required = {
        "student_id", "gender", "study_hours", "attendance",
        "previous_score", "final_score"
    }
    missing = required.difference(data.columns)
    if missing:
        raise ValueError(f"Dataset is missing required columns: {sorted(missing)}")
    if data.empty:
        raise ValueError("Dataset is empty.")
    return data


def create_visualizations(data: pd.DataFrame, output_dir: Path = OUTPUT_DIR) -> list[Path]:
    """Create and save Matplotlib and Seaborn charts."""
    output_dir.mkdir(parents=True, exist_ok=True)
    sns.set_theme(style="whitegrid")
    saved_files = []

    # 1. Matplotlib line plot: compare previous and final scores by student.
    fig, ax = plt.subplots(figsize=(9, 5))
    ax.plot(data["student_id"], data["previous_score"], marker="o", label="Previous score")
    ax.plot(data["student_id"], data["final_score"], marker="s", label="Final score")
    ax.set(title="Previous Score vs Final Score", xlabel="Student ID", ylabel="Score")
    ax.legend()
    fig.tight_layout()
    path = output_dir / "01_score_line_plot.png"
    fig.savefig(path, dpi=150)
    plt.close(fig)
    saved_files.append(path)

    # 2. Matplotlib bar chart: average final score by gender.
    averages = data.groupby("gender", as_index=False)["final_score"].mean()
    fig, ax = plt.subplots(figsize=(7, 5))
    ax.bar(averages["gender"], averages["final_score"])
    ax.set(title="Average Final Score by Gender", xlabel="Gender", ylabel="Average final score")
    fig.tight_layout()
    path = output_dir / "02_average_score_bar_chart.png"
    fig.savefig(path, dpi=150)
    plt.close(fig)
    saved_files.append(path)

    # 3. Seaborn histogram: distribution of final scores.
    fig, ax = plt.subplots(figsize=(8, 5))
    sns.histplot(data=data, x="final_score", bins=8, kde=True, ax=ax)
    ax.set(title="Distribution of Final Scores", xlabel="Final score", ylabel="Number of students")
    fig.tight_layout()
    path = output_dir / "03_final_score_histogram.png"
    fig.savefig(path, dpi=150)
    plt.close(fig)
    saved_files.append(path)

    # 4. Seaborn heatmap: correlations among numerical variables.
    numeric_data = data.select_dtypes(include="number").drop(columns=["student_id"], errors="ignore")
    correlation = numeric_data.corr()
    fig, ax = plt.subplots(figsize=(8, 6))
    sns.heatmap(correlation, annot=True, cmap="coolwarm", fmt=".2f", ax=ax)
    ax.set_title("Correlation Heatmap")
    fig.tight_layout()
    path = output_dir / "04_correlation_heatmap.png"
    fig.savefig(path, dpi=150)
    plt.close(fig)
    saved_files.append(path)

    # 5. Seaborn box plot: compare final-score spread by gender.
    fig, ax = plt.subplots(figsize=(7, 5))
    sns.boxplot(data=data, x="gender", y="final_score", ax=ax)
    ax.set(title="Final Score Distribution by Gender", xlabel="Gender", ylabel="Final score")
    fig.tight_layout()
    path = output_dir / "05_final_score_boxplot.png"
    fig.savefig(path, dpi=150)
    plt.close(fig)
    saved_files.append(path)

    return saved_files


def main() -> None:
    data = load_data()
    print("Dataset shape:", data.shape)
    print("\nFirst five rows:\n", data.head())
    print("\nMissing values:\n", data.isnull().sum())
    print("\nSummary statistics:\n", data.describe(include="all"))
    generated = create_visualizations(data)
    print("\nGenerated charts:")
    for file_path in generated:
        print(f"- {file_path.relative_to(BASE_DIR)}")


if __name__ == "__main__":
    main()
