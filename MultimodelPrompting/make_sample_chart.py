"""Draws sample_chart.png, the image used in the book's multimodal example."""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
visitors = [120, 135, 160, 158, 190, 240]
fig, ax = plt.subplots(figsize=(6, 4), dpi=150)
ax.bar(months, visitors, color="#4C78A8")
ax.set_title("Library visitors aged 13-19, first half of 2027")
ax.set_ylabel("Visitors per month")
for x, y in zip(months, visitors):
    ax.text(x, y + 3, str(y), ha="center")
fig.tight_layout()
fig.savefig(Path(__file__).with_name("sample_chart.png"))
