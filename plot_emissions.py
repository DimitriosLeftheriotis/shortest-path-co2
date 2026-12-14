"""Bar charts of mean CO2 emissions per algorithm (Figures plot_<density>_<nodes>.pdf in the paper).

Run from the repository root:  python plot_emissions.py
"""
import os
import pandas as pd
import matplotlib.pyplot as plt

algorithms = ["dijkstra", "bellman_ford", "floyd_warshall", "johnson"]
labels = ["Dijkstra", "Bellman-Ford", "Floyd-Warshall", "Johnson"]
colours = ["#4C72B0", "#55A868", "#C44E52", "#8172B3"]

densities = ["mst", "25", "50", "75", "full"]
node_sizes = [10, 100, 1000]

os.makedirs("figures/plots", exist_ok=True)

for n in node_sizes:
    for density in densities:
        values = []

        for algorithm in algorithms:
            path = f"emissions/emissions_{density}/{algorithm}_{n}.csv"
            df = pd.read_csv(path)

            emissions_mg = df["emissions"] * 1e6
            values.append(emissions_mg.mean())

        plt.figure(figsize=(4, 3))

        plt.bar(labels, values, color=colours)

        plt.title(f"Density: {density}, Nodes: {n}")
        plt.ylabel("CO2 emissions (mg)")
        
        plt.xticks(rotation=45)

        plt.tight_layout()
        plt.subplots_adjust(left=0.2, right=0.95)

        plt.savefig(
            f"figures/plots/plot_{density}_{n}.pdf",
            bbox_inches="tight",
            pad_inches=0.02
        )

        plt.close()
