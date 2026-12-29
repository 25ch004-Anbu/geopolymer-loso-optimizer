"""Random K-Fold vs GroupKFold (LOSO) evaluation on multi-study mixtures."""
from __future__ import annotations

import numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import GroupKFold, KFold, cross_val_score


def run_loso_audit(seed: int = 42) -> dict[str, float]:
    rng = np.random.default_rng(seed)
    n_studies, per_study = 6, 30
    n = n_studies * per_study
    groups = np.repeat(np.arange(n_studies), per_study)
    # Mix features: [Si/Al, NaOH_M, liquid/binder, curing_C]
    x = np.column_stack([rng.uniform(1.5, 3.8, n), rng.uniform(8, 16, n), rng.uniform(0.35, 0.55, n), rng.uniform(25, 80, n)])
    study_bias = rng.normal(0.0, 9.0, n_studies)  # unmeasured aggregate/lab bias
    y = 18.0 + 6.5 * x[:, 0] + 1.2 * x[:, 1] - 35.0 * x[:, 2] + 0.25 * x[:, 3] + study_bias[groups] + rng.normal(0, 2.0, n)

    rf = RandomForestRegressor(n_estimators=80, random_state=seed)
    r2_rand = float(np.mean(cross_val_score(rf, x, y, cv=KFold(n_splits=6, shuffle=True, random_state=seed), scoring="r2")))
    r2_loso = float(np.mean(cross_val_score(rf, x, y, cv=GroupKFold(n_splits=6), groups=groups, scoring="r2")))
    return {"R2_random_kfold": r2_rand, "R2_LOSO_group": r2_loso, "optimism_gap": float(r2_rand - r2_loso)}
