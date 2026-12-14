# The Hidden Cost of Finding the Shortest Path

Code and data for the paper **"The Hidden Cost of Finding the Shortest Path: CO₂ Emissions Across Shortest Path Algorithms in Graphs"** (Dimitrios Leftheriotis, Department of Informatics, Ionian University).

The study measures the CO₂ emissions of four all-pairs shortest-path algorithms (Dijkstra, Bellman-Ford, Floyd-Warshall and Johnson, as implemented in NetworkX) with [CodeCarbon](https://github.com/mlco2/codecarbon). The algorithms run on synthetic weighted graphs at five densities (MST, 25%, 50%, 75%, complete) and three sizes (10, 100 and 1,000 nodes).

## Repository layout

| Path | Contents |
|---|---|
| `01_generate_graphs.ipynb` | Generates the graphs as CSV edge lists (`source,target,weight`) in `graphs/`. |
| `02_convert_to_parquet.ipynb` | Converts the CSV edge lists to Parquet in `dataframes/`. |
| `03_run_algorithms.ipynb` | Runs each algorithm inside a CodeCarbon `EmissionsTracker` and writes the results to `emissions/`. |
| `plot_emissions.py` | Bar charts of CO₂ emissions per algorithm → `figures/plots/plot_<density>_<nodes>.pdf` |
| `plot_heatmaps.py` | Heatmaps of run duration per algorithm → `figures/heatmaps/heatmap_<algorithm>.png` |
| `dataframes/` | The 15 input graphs used in the paper (Parquet). |
| `emissions/` | Raw CodeCarbon output: one CSV per density × algorithm × node count (60 files). |
| `figures/` | The figures as they appear in the paper. |

## Graphs

For each node count *n*, every graph contains a random spanning tree of *n* − 1 edges (Kruskal's algorithm over a shuffled edge list). Additional random edges are then added until the graph reaches the target edge count:

| Tier | Edges |
|---|---|
| `mst` | *n* − 1 |
| `25` / `50` / `75` | *n* − 1 + 25% / 50% / 75% of the remaining edges up to the complete graph |
| `full` | *n*(*n* − 1)/2 |

The graphs are undirected. Edge weights are drawn uniformly from [1.0, 10.0] and rounded to 2 decimals. Random seeds are fixed (42 for the weights and the extra-edge selection, 0 for the edge-ordering key), so the graphs can be regenerated exactly.

The CSV files in `graphs/` are not tracked because they are large. `01_generate_graphs.ipynb` recreates them.

## Reproducing the results

```bash
git clone <this repository>
cd shortest-path-co2
python -m venv .venv
.venv\Scripts\activate          # Windows
# source .venv/bin/activate     # Linux / macOS
pip install -r requirements.txt
```

1. **Graphs (optional):** `dataframes/` already contains the input graphs. To rebuild them, run `01_generate_graphs.ipynb` and then `02_convert_to_parquet.ipynb`.
2. **Measurements:** in `03_run_algorithms.ipynb`, set `file_name` and `number_of_nodes` in the first code cell (for example `graph_100nodes_50.parquet` and `100`). Then run the cell for the matching density section. Repeat for all 15 graphs. CodeCarbon appends a row to the output CSV on every run, so delete or move the existing files in `emissions/` before re-measuring.
3. **Figures:** run `python plot_emissions.py` and `python plot_heatmaps.py` from the repository root.

The bar charts plot the mean of the `emissions` column (kg → mg). The heatmaps plot the `duration` column (seconds) of the last row in each file.

## Experimental environment

The results in `emissions/` were recorded on:

- **CPU / RAM:** 12th Gen Intel Core i5-12450H, 8 GB RAM
- **OS:** Windows 11
- **Software:** Python 3.11.4, CodeCarbon 3.2.5, run in Jupyter Notebook inside VS Code

CodeCarbon had no access to Intel RAPL on this machine. It therefore estimated CPU power from the CPU's TDP and its load, and it converted energy to CO₂ using the carbon intensity of the location it detected from the machine's IP address. Absolute values are hardware- and location-specific estimates. Expect different numbers on other machines.

Notes on the raw data:

- `emissions/emissions_full/dijkstra_1000.csv` was geolocated to Quebec, Canada (≈ 3.9 gCO₂/kWh). All other runs were geolocated to Western Greece (≈ 336.6 gCO₂/kWh).
- `emissions/emissions_mst/{bellman_ford,dijkstra,floyd_warshall}_100.csv` contain two runs each.

## Citation

If you use this code or data, please cite the paper. GitHub's **"Cite this repository"** button (from `CITATION.cff`) gives a ready-made reference for the repository.

## License

Released under the MIT License. See [LICENSE](LICENSE).
