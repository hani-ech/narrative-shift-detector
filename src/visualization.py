import pandas as pd
import matplotlib.pyplot as plt
import os
import numpy as np

# --- Configuration ---
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, '..', 'data')
INPUT_FILE = os.path.join(DATA_DIR, 'processed', 'analysis_results.csv')
OUTPUT_IMG = os.path.join(DATA_DIR, 'processed', 'narrative_divergence.png')

def plot_results():
    # 1. Load Data
    if not os.path.exists(INPUT_FILE):
        print(f"Error: {INPUT_FILE} not found. Run analysis.py first.")
        return

    df = pd.read_csv(INPUT_FILE)

    # 2. Setup Plot
    plt.style.use('ggplot') # specific visual style
    fig, ax = plt.subplots(figsize=(12, 7))

    # 3. Create Grouped Bar Chart
    x = np.arange(len(df['Topic']))
    width = 0.25

    # Plot bars
    rects1 = ax.bar(x - width, df['Sim_UK_RU'], width, label='UA vs RU (Conflict?)', color='#d62728') # Red
    rects2 = ax.bar(x, df['Sim_EN_UK'], width, label='EN vs UA (Intl. Support)', color='#2ca02c') # Green
    rects3 = ax.bar(x + width, df['Sim_EN_RU'], width, label='EN vs RU (Imp. Influence)', color='#1f77b4') # Blue

    # 4. Styling
    ax.set_ylabel('Semantic Similarity (LaBSE)')
    ax.set_title('Weaponising Culture: Narrative Divergence in Digital Heritage')
    ax.set_xticks(x)
    ax.set_xticklabels(df['Topic'], rotation=15, ha="right")
    ax.legend()
    ax.set_ylim(0, 1.1)

    # Add Threshold Line
    ax.axhline(y=0.7, color='grey', linestyle='--', alpha=0.7)
    ax.text(len(df)-1, 0.72, 'Divergence Threshold', color='grey', ha='right')

    # 5. Save
    plt.tight_layout()
    plt.savefig(OUTPUT_IMG, dpi=300)
    print(f"✅ Chart saved to: {OUTPUT_IMG}")

if __name__ == "__main__":
    plot_results()