"""Heatmaps of run duration per algorithm (Figures heatmap_<algorithm>.png in the paper).

Run from anywhere:  python plot_heatmaps.py
"""
import os
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Get the directory where the script is located
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
EMISSIONS_DIR = os.path.join(BASE_DIR, "emissions")
OUTPUT_DIR = os.path.join(BASE_DIR, "figures", "heatmaps")

# Define the components for our data gathering
densities = {
    'mst': 'emissions_mst',
    '25': 'emissions_25',
    '50': 'emissions_50',
    '75': 'emissions_75',
    'full': 'emissions_full'
}
algorithms = ['bellman_ford', 'dijkstra', 'floyd_warshall', 'johnson']
nodes = [10, 100, 1000]

def collect_durations():
    all_data = []
    
    for density_label, folder in densities.items():
        for algo in algorithms:
            for n in nodes:
                file_path = os.path.join(EMISSIONS_DIR, folder, f"{algo}_{n}.csv")
                if os.path.exists(file_path):
                    try:
                        df = pd.read_csv(file_path)
                        duration = df['duration'].iloc[-1]
                        all_data.append({
                            'Algorithm': algo.replace('_', ' ').title(),
                            'Density': density_label,
                            'Nodes': n,
                            'Duration': duration
                        })
                    except Exception as e:
                        print(f"Error reading {file_path}: {e}")
                else:
                    print(f"Warning: File not found {file_path}")
    
    return pd.DataFrame(all_data)

def create_separate_heatmaps_v2(df):
    # Increase base font scale
    sns.set_theme(style="white", font_scale=1.5)
    unique_algos = df['Algorithm'].unique()
    
    # Order for the X-axis (Densities)
    density_order = ['mst', '25', '50', '75', 'full']
    # Order for the Y-axis (Nodes) in reverse
    nodes_order = [1000, 100, 10]
    
    for algo in unique_algos:
        plt.figure(figsize=(10, 8)) # Increased size
        algo_data = df[df['Algorithm'] == algo]
        
        pivot_df = algo_data.pivot(index='Nodes', columns='Density', values='Duration')
        pivot_df = pivot_df.reindex(index=nodes_order, columns=density_order)
        
        # Larger annotations
        sns.heatmap(pivot_df, annot=True, fmt=".3f", cmap="YlOrRd", 
                    cbar_kws={'label': 'Duration (s)'},
                    annot_kws={"size": 25, "weight": "bold"})
        
        # Remove axis titles but keep tick labels large
        plt.gca().set_xlabel('')
        plt.gca().set_ylabel('')
        plt.gca().tick_params(axis='both', which='major', labelsize=16)
        
        safe_algo_name = algo.lower().replace(' ', '_')
        os.makedirs(OUTPUT_DIR, exist_ok=True)
        output_file = os.path.join(OUTPUT_DIR, f'heatmap_{safe_algo_name}.png')
        
        plt.tight_layout()
        plt.savefig(output_file, dpi=300, bbox_inches='tight')
        print(f"Heatmap for {algo} saved as '{output_file}'")
        plt.close()

if __name__ == "__main__":
    results_df = collect_durations()
    if not results_df.empty:
        print("Data collected successfully.")
        create_separate_heatmaps_v2(results_df)
    else:
        print("No data collected. Please check the file paths.")
