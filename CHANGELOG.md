# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/).

## [Unreleased]

## [1.0.2] - 2026-09-15

### Fixed (test suite only, no behavior change)
- Removed `tests/test_preset.py`, `tests/test_validator.py`: unmodified
  copies of `diamond-setup`'s own test suite, exercising only
  `diamond_setup` internals, never `afet-tensions` code.
- `tests/test_cli.py` replaced with real tests against this package's
  own `cli.py` (`run`/`h0-predict`/`s8-predict`/`benchmark`/
  `falsification-schedule`), previously a copy of diamond-setup's CLI
  tests with zero actual coverage of this package's own CLI.

## [1.0.1] - 2026-09-15

### Changed (real recalibration, changes downstream predictions)
- `GAMMA_DOMAIN` was previously solved backward so `h0_effective()`
  exactly reproduced the already-known H0 tension ratio by construction
  (no independent predictive content). Replaced with an independently
  fit value (`0.6403419953108261`, weighted least-squares regression
  across the 5 real H0 measurements in `data/hubble_tension_data.yaml`,
  chi2/dof ~= 1.40).
- `kappa` (the S8-evolution ODE rate in `crep_redshift.py`, previously
  `0.000708`, implicitly tuned to the old circular `GAMMA_DOMAIN`) was
  independently refit against the 3 real weak-lensing S8 measurements in
  `data/s8_measurements.yaml` (KiDS-1000, DES Y3, HSC; Planck excluded as
  the z=1100 boundary anchor). New value: `0.00042269029427273555`,
  chi2/dof ~= 0.17.
- Added `scripts/fit_gamma_domain_and_kappa.py`: reproducible fit script,
  reads the bundled data files directly. Re-run whenever those files are
  revised.
- Downstream consequence, disclosed not hidden: `H0_local` prediction
  shifts from 73.0 to ~72.4 km/s/Mpc (still within SH0ES's own 1.04
  sigma), `S8(z=0)` shifts from ~0.759 to ~0.770 (now within 0.5 sigma of
  all three real weak-lensing surveys, versus a ~2-3 sigma miss under a
  naive Gamma-only refit that left kappa untouched). LIGO's omega_RIG
  prediction is unaffected (no Gamma_domain/kappa dependency).
- `tests/test_afet_tensions.py` and `benchmark.py`'s `TENSIONS_TARGETS`:
  tolerances updated to match each measurement's own real reported sigma
  (previously tighter, arbitrary values that implicitly encoded the
  circular construction rather than real observational uncertainty).
- README.md: benchmark table and Python API example updated to the new
  values; added a "Kalibrierung" section documenting the fit method and
  how to reproduce it.

No change to `BETA_LOCAL`, `BETA_CMB`, `SIGMA_PHI`, `V_RIG`, or
`OMEGA_RIG_HZ`. The separate, smaller `beta_eff` round-trip circularity
in `desi_prediction.py` is a distinct, not-yet-addressed issue (tracked
in `crep-utac-afet-formalism/FOLLOWUP_TICKETS.md`), not touched here.
62/63 tests pass; the one failure is a pre-existing, unrelated CLI
version-string issue shared with `resilience-core` and `scope-resilience`
(tracked separately, see `FOLLOWUP_TICKETS.md`).

## [1.0.0] - 2026
### Added
- Initial v1.0.0 release as part of the GenesisAeon ecosystem-wide 1.0.0
  milestone.
- `CHANGELOG.md`, `RELEASE_GUIDE.md`, `CONTRIBUTING.md`, issue/PR templates.
- Citation section with Zenodo DOI badge in `README.md`.

### Changed
- `pyproject.toml` version bumped from `0.1.0` to `1.0.0`; development
  status classifier updated to "Production/Stable".
- `.zenodo.json` updated with `version` and `communities` (genesisaeon)
  fields.
