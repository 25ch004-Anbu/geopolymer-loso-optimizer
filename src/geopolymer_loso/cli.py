from __future__ import annotations

import argparse
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from geopolymer_loso.audit import run_loso_audit


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--out-dir", default="results")
    out_dir = Path(p.parse_args().out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    r = run_loso_audit()
    plt.figure(figsize=(7.6, 4.2), dpi=180)
    plt.bar(["Random K-Fold\n(Leaky)", "LOSO GroupKFold\n(Honest)"], [r["R2_random_kfold"], r["R2_LOSO_group"]], color=["#dc2626", "#0f766e"])
    plt.ylabel("Cross-Validated R²")
    plt.title(f"Geopolymer ML Study-Bias Leakage (Gap = {r['optimism_gap']:.3f})")
    plt.ylim(0, 1.0)
    plt.grid(axis="y", alpha=0.25)
    plt.tight_layout()
    plt.savefig(out_dir / "overview.png", dpi=180, bbox_inches="tight")
    plt.close()
    (out_dir / "summary.json").write_text(json.dumps({"project_id": "F-06", "data_origin": "synthetic_multi_study_dataset", **r}, indent=2), encoding="utf-8")
    (out_dir / "VERIFICATION_REPORT.md").write_text(f"# F-06 Verification Report\n\n- **Random K-Fold R²:** {r['R2_random_kfold']:.3f}\n- **LOSO GroupKFold R²:** {r['R2_LOSO_group']:.3f}\n- **Leakage optimism gap:** {r['optimism_gap']:.3f}\n", encoding="utf-8")


if __name__ == "__main__":
    main()
