"""Basic tests for the Day 5 visualization project."""
from pathlib import Path

import pandas as pd
import pytest

from visualisation import create_visualizations, load_data


def test_load_data_has_rows_and_expected_columns():
    data = load_data()
    assert not data.empty
    assert {"study_hours", "attendance", "previous_score", "final_score"}.issubset(data.columns)


def test_create_visualizations_generates_five_png_files(tmp_path: Path):
    data = load_data()
    generated = create_visualizations(data, tmp_path)
    assert len(generated) == 5
    assert all(path.exists() and path.stat().st_size > 0 for path in generated)


def test_load_data_rejects_missing_columns(tmp_path: Path):
    bad_file = tmp_path / "bad.csv"
    pd.DataFrame({"student_id": [1]}).to_csv(bad_file, index=False)
    with pytest.raises(ValueError, match="missing required columns"):
        load_data(bad_file)
