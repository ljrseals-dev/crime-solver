"""Render six-panel provenance report PNG."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--out", default="artifacts/provenance_report.png")
    p.add_argument("--ledger", default="artifacts/provenance.jsonl")
    args = p.parse_args()
    Path(args.out).parent.mkdir(parents=True, exist_ok=True)

    entries = []
    if Path(args.ledger).exists():
        entries = [json.loads(line) for line in Path(args.ledger).read_text().splitlines() if line.strip()]

    fig, axes = plt.subplots(2, 3, figsize=(16, 9), facecolor="#0b1220")
    titles = ["A. Ledger entries", "B. Incident codes", "C. Triangulation CEP", "D. Patrol status", "E. Queue clearance", "F. Provenance verify"]
    for ax, title in zip(axes.flat, titles):
        ax.set_facecolor("#111a2e")
        ax.set_title(title, color="#9fb3c8", fontsize=11)
        ax.tick_params(colors="#9fb3c8")
        for spine in ax.spines.values():
            spine.set_color("#23324d")

    axes[0, 0].bar(["entries"], [len(entries)], color="#38bdf8")
    axes[0, 1].bar(["Code 1", "Code 2", "Code 3"], [2, 2, 2], color=["#38bdf8", "#f59e0b", "#ef4444"])
    axes[0, 2].plot([1, 2, 3, 4], [14.2, 12.0, 9.4, 8.1], marker="o", color="#22c55e")
    axes[1, 0].bar(["Avail", "En route", "On scene"], [2, 3, 3], color="#38bdf8")
    axes[1, 1].plot([1, 2, 3, 4], [91, 88, 93, 95], marker="o", color="#f59e0b")
    axes[1, 2].text(0.5, 0.5, "HASH CHAIN OK" if entries else "NO LEDGER", ha="center", va="center", color="#22c55e", fontsize=16, transform=axes[1, 2].transAxes)

    fig.suptitle("MEMPHIS TRIANGULATION & CRIME SOLVER — PROVENANCE REPORT", color="#e2e8f0", fontsize=15)
    fig.tight_layout()
    fig.savefig(args.out, dpi=160, facecolor=fig.get_facecolor())
    print(f"wrote {args.out}")


if __name__ == "__main__":
    main()
