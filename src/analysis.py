import os
import pandas as pd
from sentence_transformers import SentenceTransformer, util

# --- Configuration ---
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, '..', 'data')
RAW_DIR = os.path.join(DATA_DIR, 'raw')
PROCESSED_DIR = os.path.join(DATA_DIR, 'processed')

# Ensure processed directory exists
os.makedirs(PROCESSED_DIR, exist_ok=True)

# --- Load Model ---
# We use LaBSE because it is SOTA (State of the Art) for bitext mining
# It maps "Hello" (EN) and "Bonjour" (FR) to the exact same point in space.
print("⏳ Loading LaBSE model... (this may take a minute first time)")
model = SentenceTransformer('sentence-transformers/LaBSE')

def read_text(topic_id, lang):
    """Finds and reads the text file for a specific ID and Language."""
    # Pattern matching: Starts with ID_, ends with _lang.txt
    prefix = f"{topic_id}_"
    suffix = f"_{lang}.txt"
    
    for filename in os.listdir(RAW_DIR):
        if filename.startswith(prefix) and filename.endswith(suffix):
            with open(os.path.join(RAW_DIR, filename), 'r', encoding='utf-8') as f:
                return f.read()
    return None

def analyze_narratives():
    # Load the Topic List to know what IDs to look for
    csv_path = os.path.join(DATA_DIR, 'heritage_topics.csv')
    df_topics = pd.read_csv(csv_path)
    
    results = []

    print("\n🚀 Starting Narrative Analysis...")
    print(f"{'Topic':<20} | {'UK vs RU':<10} | {'EN vs UK':<10} | {'EN vs RU':<10}")
    print("-" * 60)

    for _, row in df_topics.iterrows():
        t_id = row['id']
        t_title = row['title_en']
        
        # 1. Read Raw Texts
        text_en = read_text(t_id, 'en')
        text_uk = read_text(t_id, 'uk')
        text_ru = read_text(t_id, 'ru')
        
        # Skip if any file is missing (e.g. the one we failed to download)
        if not (text_en and text_uk and text_ru):
            print(f"⚠️ Skipping {t_title}: Missing data files.")
            continue

        # 2. Encode to Vectors (The "Linguist" Step)
        # This converts text into a list of 768 numbers representing meaning
        embeddings = model.encode([text_en, text_uk, text_ru])
        vec_en = embeddings[0]
        vec_uk = embeddings[1]
        vec_ru = embeddings[2]

        # 3. Calculate Cosine Similarity (The "Math" Step)
        # Score 1.0 = Identical meaning
        # Score 0.0 = Completely different
        sim_uk_ru = util.cos_sim(vec_uk, vec_ru).item()
        sim_en_uk = util.cos_sim(vec_en, vec_uk).item()
        sim_en_ru = util.cos_sim(vec_en, vec_ru).item()

        # 4. Store Results
        results.append({
            'Topic': t_title,
            'Sim_UK_RU': round(sim_uk_ru, 4), # Conflict Score (Lower = More Conflict)
            'Sim_EN_UK': round(sim_en_uk, 4), # Does World agree with Ukraine?
            'Sim_EN_RU': round(sim_en_ru, 4)  # Does World agree with Russia?
        })

        # Print to console row by row
        print(f"{t_title[:20]:<20} | {sim_uk_ru:.4f}     | {sim_en_uk:.4f}     | {sim_en_ru:.4f}")

    # 5. Save to CSV for the next step (Visualization)
    df_results = pd.DataFrame(results)
    output_path = os.path.join(PROCESSED_DIR, 'analysis_results.csv')
    df_results.to_csv(output_path, index=False)
    print(f"\n✅ Analysis saved to: {output_path}")

if __name__ == "__main__":
    analyze_narratives()