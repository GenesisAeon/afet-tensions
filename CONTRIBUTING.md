# Contributing

Thanks for your interest in contributing to `afet-tensions`, GenesisAeon
Package 34!

## Getting started

1. Fork and clone the repository.
2. Create a virtual environment: `python -m venv .venv && source .venv/bin/activate`
   (or `.venv\Scripts\activate` on Windows).
3. Install in editable mode with dev dependencies: `pip install -e ".[dev]"`.
4. Run the test suite: `pytest`.

## Code style

- Format and lint with `ruff format` / `ruff check`.
- Type-check with `mypy` (this repo uses `strict = true`).
- Keep functions documented with docstrings.

## Diamond Interface

`afet_tensions.AFETTensions` implements the GenesisAeon Diamond Interface
(`run_cycle`, `get_crep_state`, `get_utac_state`, `get_phase_events`,
`to_zenodo_record`). Any change to these methods' signatures or return
shapes is a **breaking change** and requires a MAJOR version bump (see
`RELEASE_GUIDE.md`).

## Pull requests

- One logical change per PR.
- Add or update tests for any behavioral change.
- Update `CHANGELOG.md` under an `## [Unreleased]` section.
- Fill out the PR template (`.github/PULL_REQUEST_TEMPLATE.md`).

## Reporting issues

Please use the issue templates in `.github/ISSUE_TEMPLATE/` — they help us
triage bug reports vs. feature requests quickly.

## Scientific claims

This package makes falsifiable predictions about the Hubble tension and
S₈ discrepancy (DESI DR2, Euclid DR1, LIGO O5). If your contribution
touches the underlying model (β-hierarchy, CREP redshift evolution,
benchmark targets), please cite the source and clearly mark speculative
vs. validated claims.
