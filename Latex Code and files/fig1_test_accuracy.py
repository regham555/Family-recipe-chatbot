"""Figure 1: test accuracy per question type.
Base and QLoRA come from the current notebook run.
RAG_PENDING=True draws the RAG bars hatched (values from the previous run).
After re-running RAG, put the new numbers in RAG and set RAG_PENDING=False.
"""
import matplotlib.pyplot as plt
import numpy as np

types = ["quantity", "included", "not used", "overall"]
BASE  = [32.9, 67.7, 69.2, 55.2]
QLORA = [51.3, 79.0, 76.9, 68.0]
RAG   = [93.4, 100.0, 95.4, 96.1]
RAG_PENDING = False

series = [("Base Mistral-7B", BASE, "#9aa3ad", None),
          ("QLoRA finetuned", QLORA, "#2f6db5", None),
          ("RAG (base + top-3)", RAG, "#e8742a", "///" if RAG_PENDING else None)]
x = np.arange(len(types)); w = 0.26
fig, ax = plt.subplots(figsize=(5.2, 2.6))
for i, (name, vals, color, hatch) in enumerate(series):
    b = ax.bar(x + (i - 1) * w, vals, w, label=name, color=color, hatch=hatch,
               edgecolor="white" if hatch else color, linewidth=0)
    ax.bar_label(b, labels=[f"{v:.0f}" for v in vals], fontsize=6, padding=1.5)
ax.axhline(25, color="black", linestyle="--", linewidth=0.8)
ax.text(3.42, 26.5, "chance", fontsize=6, ha="right")
ax.set_xticks(x, types, fontsize=7); ax.tick_params(axis="y", labelsize=7)
ax.set_ylabel("test accuracy (%)", fontsize=7); ax.set_ylim(0, 108)
ax.spines[["top", "right"]].set_visible(False)
ax.legend(loc="lower center", bbox_to_anchor=(0.5, 1.02), ncol=3, fontsize=6, frameon=False)
fig.tight_layout()
fig.savefig("fig1_test_accuracy.pdf")
fig.savefig("fig1_test_accuracy.png", dpi=200)
