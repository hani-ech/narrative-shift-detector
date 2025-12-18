import pandas as pd
import wikipediaapi
import os
import time

# --- Configuration ---
# 1. Define paths relative to this script
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, '..', 'data')
CSV_PATH = os.path.join(DATA_DIR, 'heritage_topics.csv')
RAW_OUTPUT_DIR = os.path.join(DATA_DIR, 'raw')

# 2. Ensure output directory exists
os.makedirs(RAW_OUTPUT_DIR, exist_ok=True)

# 3. Initialize Wikipedia API with a proper User-Agent (Required by Wiki policy)
# Format: 'ProjectName/Version (Contact Info)'
USER_AGENT = 'CrossCultureNLP/1.0 (hanieh.habibi@example.com)'
wiki_en = wikipediaapi.Wikipedia(user_agent=USER_AGENT, language='en')
wiki_uk = wikipediaapi.Wikipedia(user_agent=USER_AGENT, language='uk')
wiki_ru = wikipediaapi.Wikipedia(user_agent=USER_AGENT, language='ru')

def save_text(filename, text):
    """Helper to save text to data/raw/"""
    filepath = os.path.join(RAW_OUTPUT_DIR, filename)
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(text)
    print(f"✅ Saved: {filename}")

def fetch_and_save(row):
    """Fetches EN, UK, RU pages for a single CSV row"""
    topic_id = row['id']
    topic_name = row['title_en'].replace(" ", "_") # clear filename friendly
    
    # Mapping languages to their specific API objects and column names
    tasks = [
        ('en', wiki_en, row['title_en']),
        ('uk', wiki_uk, row['title_uk']),
        ('ru', wiki_ru, row['title_ru'])
    ]

    print(f"\n--- Processing ID {topic_id}: {topic_name} ---")

    for lang_code, wiki_obj, page_title in tasks:
        try:
            page = wiki_obj.page(page_title)
            
            if page.exists():
                # We save the SUMMARY for this prototype (it contains the core narrative).
                # If you want full text later, change .summary to .text
                content = page.summary 
                
                # Naming Convention: ID_Topic_Lang.txt (e.g., 1_Borscht_en.txt)
                filename = f"{topic_id}_{topic_name}_{lang_code}.txt"
                save_text(filename, content)
            else:
                print(f"⚠️  Missing page in {lang_code}: {page_title}")
                
        except Exception as e:
            print(f"❌ Error fetching {lang_code}: {e}")

def main():
    if not os.path.exists(CSV_PATH):
        print(f"Error: CSV file not found at {CSV_PATH}")
        return

    # Load the CSV
    df = pd.read_csv(CSV_PATH)
    print(f"Loaded {len(df)} topics from CSV.")

    # Iterate through rows
    for index, row in df.iterrows():
        fetch_and_save(row)
        time.sleep(1) # Be polite to the API

    print("\n🎉 Scraping complete! Check the 'data/raw/' folder.")

if __name__ == "__main__":
    main()