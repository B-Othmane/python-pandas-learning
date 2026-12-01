import matplotlib.pyplot as plt
import numpy as np

x = np.array([2020, 2021, 2023, 2026])

y1 = np.array([13, 14, 40, 20])

y2 = np.array([30, 34, 20, 15])

y3 = np.array([-12, 14, 15, -2])

plt.grid(axis="y",
        linewidth=2,
        color="lightgray",
        linestyle="dashed" )

line_style = dict(marker=".",
                  markersize=20,
                  markerfacecolor="#b00100",
                  markeredgecolor="#b00100",
                  linestyle="dashed",
                  linewidth=4)

plt.title("Class size", fontsize=20,
                        family="arial",
                        fontweight="bold",
                        color="#190f5e")

plt.xlabel("Year", fontsize=10,
                   family="arial",
                   fontweight="bold",
                   color="#2e58ac")

plt.ylabel("Students", fontsize=10,
                       family="arial",
                       fontweight="bold",
                       color="#2e58ac")

plt.tick_params(axis="both",
                colors="#116829")

plt.plot(x, y1, color="red", **line_style)

plt.plot(x, y2, color="green", **line_style)

plt.plot(x, y3, color="yellow", **line_style)

plt.xticks(x)

plt.show()
