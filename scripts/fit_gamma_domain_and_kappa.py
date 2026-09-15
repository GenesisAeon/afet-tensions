"""Reproducible independent fit of GAMMA_DOMAIN and kappa from real data.

Replaces the circular 2-point construction previously in constants.py.
GAMMA_DOMAIN is fit via weighted least-squares across the 5 real H0
measurements in data/hubble_tension_data.yaml. kappa (the S8-evolution
ODE rate in crep_redshift.py) is then fit, holding the new GAMMA_DOMAIN
fixed, via weighted least-squares across the 3 real weak-lensing S8
measurements in data/s8_measurements.yaml (Planck is excluded from the
kappa fit: it is used as the z=1100 boundary condition/anchor, not a
free-fit target -- s8_at_z(1100) always returns S8_CMB by construction).

Run this script to reproduce/update both constants whenever the bundled
data files are revised.
"""
from __future__ import annotations

import math
from pathlib import Path

import yaml
from scipy.optimize import minimize_scalar

from afet_tensions.constants import BETA_CMB, BETA_LOCAL, H0_CMB, S8_CMB, SIGMA_PHI
from afet_tensions.crep_redshift import CREPRedshiftEvolution

DATA_DIR = Path(__file__).parent.parent / "data"


def _beta_for(measurement_type: str) -> float:
    return BETA_LOCAL if measurement_type == "late_universe" else BETA_CMB


def _h0_pred(gamma: float, beta: float) -> float:
    return H0_CMB * math.exp(beta * SIGMA_PHI * gamma)


def fit_gamma_domain() -> dict[str, object]:
    data = yaml.safe_load((DATA_DIR / "hubble_tension_data.yaml").read_text(encoding="utf-8"))
    measurements = data["measurements"]

    def chi2(gamma: float) -> float:
        return sum(
            ((m["h0"] - _h0_pred(gamma, _beta_for(m["type"]))) / m["sigma"]) ** 2
            for m in measurements
        )

    result = minimize_scalar(chi2, bounds=(0.01, 5.0), method="bounded")
    dof = len(measurements) - 1
    residuals = [
        {
            "name": m["name"],
            "observed": m["h0"],
            "predicted": _h0_pred(result.x, _beta_for(m["type"])),
            "residual_sigma": (m["h0"] - _h0_pred(result.x, _beta_for(m["type"]))) / m["sigma"],
        }
        for m in measurements
    ]
    return {"gamma_domain": result.x, "chi2": result.fun, "dof": dof,
            "chi2_per_dof": result.fun / dof, "residuals": residuals}


def fit_kappa(gamma_domain: float) -> dict[str, object]:
    data = yaml.safe_load((DATA_DIR / "s8_measurements.yaml").read_text(encoding="utf-8"))
    # Weak-lensing surveys only -- treated as z=0 per the package's own
    # existing s8_late()/s8_at_z(0.0) convention (no per-survey z bundled).
    # Planck excluded: it is the z=1100 anchor, not a free-fit target.
    wl_surveys = [m for m in data["surveys"] if m["method"].lower().startswith("weak")]

    def chi2(kappa: float) -> float:
        crep = CREPRedshiftEvolution(kappa=kappa, gamma_cmb=gamma_domain)
        pred = crep.s8_at_z(0.0)
        return sum(((m["s8"] - pred) / m["sigma"]) ** 2 for m in wl_surveys)

    result = minimize_scalar(chi2, bounds=(1e-6, 0.01), method="bounded")
    crep_check = CREPRedshiftEvolution(kappa=result.x, gamma_cmb=gamma_domain)
    pred = crep_check.s8_at_z(0.0)
    dof = len(wl_surveys) - 1
    residuals = [
        {"name": m["name"], "observed": m["s8"], "predicted": pred,
         "residual_sigma": (m["s8"] - pred) / m["sigma"]}
        for m in wl_surveys
    ]
    return {"kappa": result.x, "s8_z0_predicted": pred, "chi2": result.fun,
            "dof": dof, "chi2_per_dof": result.fun / dof if dof else float("nan"),
            "residuals": residuals}


if __name__ == "__main__":
    import json
    gamma_result = fit_gamma_domain()
    kappa_result = fit_kappa(gamma_result["gamma_domain"])
    print(json.dumps({"gamma_domain_fit": gamma_result, "kappa_fit": kappa_result}, indent=2))
