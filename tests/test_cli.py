"""Tests for afet-tensions's own CLI (src/afet_tensions/cli.py)."""

from typer.testing import CliRunner

from afet_tensions.cli import app

runner = CliRunner()


def test_run_shows_cycle_results():
    result = runner.invoke(app, ["run"])
    assert result.exit_code == 0, result.output
    assert "Cycle Results" in result.output
    assert "H\u2080 local" in result.output or "H0 local" in result.output


def test_h0_predict():
    result = runner.invoke(app, ["h0-predict", "--z", "0.5"])
    assert result.exit_code == 0, result.output
    assert "H\u2080_eff" in result.output or "H0_eff" in result.output


def test_s8_predict():
    result = runner.invoke(app, ["s8-predict", "--z", "0.5"])
    assert result.exit_code == 0, result.output
    assert "S\u2088" in result.output or "S8" in result.output


def test_benchmark_runs_and_reports_consistently():
    from afet_tensions.benchmark import run_benchmark

    result = runner.invoke(app, ["benchmark"])
    expected_results = run_benchmark()
    expected_exit_code = 0 if all(expected_results.values()) else 1
    assert result.exit_code == expected_exit_code, result.output
    assert "Benchmark" in result.output


def test_falsification_schedule():
    result = runner.invoke(app, ["falsification-schedule"])
    assert result.exit_code == 0, result.output
    assert "DESI DR2" in result.output
    assert "Euclid DR1" in result.output
    assert "LIGO O5" in result.output
