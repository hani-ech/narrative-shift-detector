# Cross-Lingual Narrative Divergence in Digital Heritage
### A Prototype for Detecting "Weaponised Culture" on Wikipedia

**Author:** Hanieh Habibi  
**Context:** Proof of Concept for CROSS 2026 Project (EPFL DHLAB / UNIL)  
**Status:** Prototype v1.0

---

## 1. Project Overview
This project is a multilingual NLP pipeline designed to detect **narrative manipulation** in digital heritage. 

By analyzing Wikipedia articles on contested Ukrainian cultural heritage topics (e.g., *Borscht*, *Crimean Tatar Ornaments*), the system quantifies the "semantic gap" between the **Global narrative** (English), the **Indigenous narrative** (Ukrainian), and the **Adversarial narrative** (Russian).

The goal is to automate the detection of bias, "structural erasure," and historical revisionism without relying on keyword translation.

## 2. Methodology: Narrative Triangulation
The pipeline does not use simple translation. Instead, it utilizes **Language-Agnostic BERT Sentence Embeddings (LaBSE)** to map sentences from different languages into a shared vector space.

### The Pipeline
1.  **Extract (Scraper):** Fetches summaries for targeted cultural topics from English (`en`), Ukrainian (`uk`), and Russian (`ru`) Wikipedia using the `wikipedia-api`.
2.  **Transform (NLP):** Encodes texts into high-dimensional vectors (768 dimensions) using `sentence-transformers/LaBSE`.
3.  **Analyze (Math):** Calculates **Cosine Similarity** between language pairs to detect divergence:
    * **UK vs RU:** Detects direct narrative conflict.
    * **EN vs UA:** Measures global alignment with the indigenous view.
    * **EN vs RU:** Measures the influence of the adversarial narrative on the global view.
4.  **Visualize:** Generates a grouped bar chart to highlight topics exceeding a "divergence threshold."

## 3. Key Findings (Prototype Results)
The analysis of 5 pilot topics revealed three distinct categories of manipulation:

| Topic | Conflict Score (UK-RU) | Linguistic Phenomenon Detected |
| :--- | :--- | :--- |
| **Kosiv Painted Ceramics** | **0.47 (High Divergence)** | **Structural Erasure:** The Russian entry merges this specific art form into a general geographic page, erasing its distinct cultural status. |
| **Örnek (Ornament)** | **0.65 (High Divergence)** | **Political Isolation:** The English consensus aligns with Ukraine (0.88), while the Russian text diverges significantly (0.52), likely stripping political/indigenous context. |
| **Borscht** | **0.74 (Moderate)** | **Cultural Dilution:** While semantically similar, the English narrative leans slightly closer to the Russian "regional" framing than the Ukrainian "national" framing. |

![Narrative Divergence Chart](data/processed/narrative_divergence.png)

## 4. Technical Stack
* **Language:** Python 3.9+
* **NLP Model:** `sentence-transformers` (LaBSE) - Chosen for its state-of-the-art bitext mining capabilities.
* **Data Handling:** `pandas` for structural data, `wikipedia-api` for retrieval.
* **Visualization:** `matplotlib` for generating report-ready figures.

## 5. Project Structure
The project follows standard data engineering practices, separating configuration, raw data, and source code.

narrative-shift-detector/
├── data/
│   ├── heritage_topics.csv        # Configuration: The "Menu" of topics to scrape
│   ├── raw/                       # Immutable raw text files (scraped)
│   └── processed/                 # Generated insights (CSV + Charts)
├── src/
│   ├── scraper.py                 # ETL: Fetches data from Wiki API
│   ├── analysis.py                # NLP: Calculates semantic embeddings
│   └── visualization.py           # Viz: Generates the findings chart
├── requirements.txt
└── README.md