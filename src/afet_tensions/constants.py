H0_LOCAL = 73.04
H0_CMB = 67.4
H0_RATIO = H0_LOCAL / H0_CMB
SIGMA_PHI = 1 / 16
BETA_LOCAL = 1.8
BETA_CMB = 0.05
# GAMMA_DOMAIN: independently fit via weighted least-squares regression
# across the 5 real H0 measurements in data/hubble_tension_data.yaml
# (2026-09-15), replacing the previous circular 2-point exact-match
# construction (GAMMA_DOMAIN = log(H0_RATIO)/((BETA_LOCAL-BETA_CMB)*SIGMA_PHI),
# which was solved so h0_effective() exactly reproduced the already-known
# H0 ratio by construction, with no independent predictive content).
# Reproducible via scripts/fit_gamma_domain_and_kappa.py.
# Fit quality: chi2/dof ~= 1.40 (5 points, 1 free parameter). Two points
# show moderate tension under the simple two-category (early/late) beta
# model: TRGB residual -1.55 sigma, DESI DR1 residual +1.59 sigma --
# disclosed, not hidden. This is a first independent estimate, not a
# final precision calibration (same honesty standard as AMOC's "OPEN"
# status in benchmarks/amoc_calibration.py).
GAMMA_DOMAIN = 0.6403419953108261
S8_CMB = 0.832
S8_WL = 0.759
V_RIG = 1352.12
C_KM_S = 299792.458
OMEGA_RIG_HZ = (V_RIG / C_KM_S) * SIGMA_PHI * H0_CMB
