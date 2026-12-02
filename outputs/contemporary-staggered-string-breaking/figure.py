"""Wilson-line ground weight and scaled gap near the three-bond resonance."""
from pathlib import Path
import json

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

here = Path(__file__).resolve().parent
sample = json.loads((here.parents[0] / "2025-where-the-flux-lives/results/staggered-string.json").read_text())
three = next(case for case in sample if case["links"] == 3)
run = min(three["samples"], key=lambda row: row["t"])
x = np.linspace(-2, 2, 200)
fig, axes = plt.subplots(1, 2, figsize=(7.1, 3.0), constrained_layout=True)
axes[0].plot(x, np.sqrt(1+x*x), color="#22627d")
axes[1].plot(x, (1+x/np.sqrt(1+x*x))/2, color="#22627d", label="doublet limit")
offset = [-1, 0, 1]
lo, hi = sorted(run["detuned"], key=lambda row: row["offset_in_gaps"])
axes[0].scatter(offset, [lo["gap_ratio"], 1., hi["gap_ratio"]], color="#ac4b2d", zorder=3)
axes[1].scatter(offset, [lo["wilson_weights"][0],run["interacting_wilson_weights"][0],
                         hi["wilson_weights"][0]], color="#ac4b2d", zorder=3, label="colour spectrum")
axes[0].set_ylabel(r"$(E_1-E_0)/\Delta_{\min}$")
axes[1].set_ylabel("Wilson-line ground weight")
for ax in axes:
    ax.set_xlabel(r"$(b-b_*)/\Delta_{\min}$")
axes[1].legend(frameon=False, fontsize=8)
fig.savefig(here / "resonance.png", dpi=210)
