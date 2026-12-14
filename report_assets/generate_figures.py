"""Generate paper figures strictly from retained AETHER result artifacts."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

METHOD_ORDER = ["matched_random", "greedy", "beam", "flat_ppo", "receiver_only"]
METHOD_LABELS = ["Random", "Greedy", "Beam", "Flat PPO", "Receiver only"]


def _save(figure: plt.Figure, output: Path, stem: str) -> None:
    for suffix in ("png", "svg"):
        figure.savefig(output / f"{stem}.{suffix}", dpi=300, bbox_inches="tight")
    plt.close(figure)


def generate(results: Path, output: Path) -> None:
    """Render search and repair figures from independently retained JSON."""
    output.mkdir(parents=True, exist_ok=True)
    search = json.loads((results / "search_comparison/search_results.json").read_text())
    report = json.loads((results / "causal_core_report/causal_core_report.json").read_text())

    faithfulness: list[float] = []
    forward_means: list[float] = []
    forward_ranges: list[tuple[int, int]] = []
    for method in METHOD_ORDER:
        rows = [row for row in search.values() if row["method"] == method]
        faithfulness.append(float(np.mean([row["evaluation"]["faithfulness"] for row in rows])))
        forwards = [row["ledger"]["model_forward_steps"] for row in rows]
        forward_means.append(float(np.mean(forwards)))
        forward_ranges.append((min(forwards), max(forwards)))

    figure, axes = plt.subplots(1, 2, figsize=(10.5, 3.8))
    colours = ["#173b67", "#255d93", "#4f7cac", "#9b4d96", "#68737d"]
    positions = np.arange(len(METHOD_ORDER))
    axes[0].bar(positions, faithfulness, color=colours)
    axes[0].set_ylim(0.88, 1.005)
    axes[0].set_ylabel("Terminal mechanism faithfulness")
    axes[0].set_xticks(positions, METHOD_LABELS, rotation=24, ha="right")
    axes[0].grid(axis="y", alpha=0.22)
    for index, value in enumerate(faithfulness):
        axes[0].text(index, value + 0.002, f"{value:.3f}", ha="center", fontsize=8)

    low = [mean - bounds[0] for mean, bounds in zip(forward_means, forward_ranges)]
    high = [bounds[1] - mean for mean, bounds in zip(forward_means, forward_ranges)]
    axes[1].bar(positions, forward_means, color=colours)
    axes[1].errorbar(positions, forward_means, yerr=[low, high], fmt="none", color="black", capsize=3)
    axes[1].set_ylabel("Consumed model-forward steps")
    axes[1].set_xticks(positions, METHOD_LABELS, rotation=24, ha="right")
    axes[1].grid(axis="y", alpha=0.22)
    figure.suptitle("Matched-search outcomes across seeds 11, 22 and 33")
    figure.text(0.5, -0.08, "PPO matched the message solution but consumed more forwards; this is not evidence of RL superiority.", ha="center", fontsize=9)
    _save(figure, output, "search_faithfulness_and_cost")

    cohorts = ["development_audit", "locked_validation", "once_only_test"]
    labels = ["Development\n(n=4)", "Validation\n(n=8)", "Once-only test\n(n=8)"]
    baseline = [report["metrics"][name]["baseline_attacked_accuracy"] for name in cohorts]
    repaired = [report["metrics"][name]["repair_attacked_recovery_accuracy"] for name in cohorts]
    clean = [report["metrics"][name]["repair_clean_accuracy"] for name in cohorts]
    intervals = [report["metrics"][name]["repair_attacked_wilson_95"] for name in cohorts]
    lower = [value - interval[0] for value, interval in zip(repaired, intervals)]
    upper = [interval[1] - value for value, interval in zip(repaired, intervals)]

    figure, axis = plt.subplots(figsize=(8.2, 4.2))
    width = 0.25
    positions = np.arange(len(cohorts))
    axis.bar(positions - width, baseline, width, label="No defense: attacked accuracy", color="#a5adb5")
    axis.bar(positions, repaired, width, label="L20H5: attacked recovery", color="#173b67")
    axis.errorbar(positions, repaired, yerr=[lower, upper], fmt="none", color="black", capsize=4, label="Wilson 95% CI")
    axis.bar(positions + width, clean, width, label="L20H5: clean accuracy", color="#4f7cac")
    axis.set_ylim(0, 1.14)
    axis.set_ylabel("Proportion of unique cases")
    axis.set_xticks(positions, labels)
    axis.grid(axis="y", alpha=0.22)
    axis.legend(loc="upper left", fontsize=8)
    axis.set_title("Paired-clean-donor receiver repair across frozen cohorts")
    figure.text(0.5, -0.04, "Seeds are deterministic repetitions, not additional independent cases. The repair requires an oracle clean donor.", ha="center", fontsize=9)
    _save(figure, output, "repair_recovery_by_cohort")

    sources = [
        results / "search_comparison/search_results.json",
        results / "causal_core_report/causal_core_report.json",
    ]
    generated = sorted(path for path in output.glob("*.png")) + sorted(path for path in output.glob("*.svg"))
    manifest = {
        "schema_version": "aether.report-figures.v1",
        "source_artifacts": {
            path.relative_to(results).as_posix(): hashlib.sha256(path.read_bytes()).hexdigest()
            for path in sources
        },
        "generated_figures": {
            path.name: hashlib.sha256(path.read_bytes()).hexdigest() for path in generated
        },
        "note": "All plotted values are read from retained artifacts; no values are manually entered.",
    }
    (output / "figure_manifest.json").write_text(
        json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--results", type=Path, required=True, help="Path to results/phase1")
    parser.add_argument("--output", type=Path, default=Path("report_assets/figures"))
    arguments = parser.parse_args()
    generate(arguments.results.resolve(), arguments.output.resolve())


if __name__ == "__main__":
    main()
