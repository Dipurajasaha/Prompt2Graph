# LLM Knowledge Graph Pipeline

This project provides an end-to-end pipeline for extracting structured knowledge graphs and tabular data from unstructured web content using LLMs and DSPy.

## Features
- Scrapes and cleans text from URLs
- Extracts entities and canonical tag types using DSPy
- Deduplicates entities with confidence loops
- Extracts validated relationships
- Generates Mermaid diagrams
- Produces a `tags.csv` file for downstream use

## Project Structure
```
llm-knowledge-graph/
├── README.md
├── requirements.txt
├── .gitignore
│
├── notebook/
│   └── pipeline.ipynb
│
├── src/
│   ├── __init__.py
│   ├── config.py
│   ├── llm.py
│   ├── ingestion.py
│   ├── processing.py
│   ├── output.py
│   └── utils.py
│
├── data/
│   ├── intermediate/
│   │   ├── entities.json
│   │   ├── deduplicated_entities.json
│   │   └── relationships.json
│   │
│   └── final/
│       ├── tags.csv
│       ├── mermaid_1.md
│       ├── mermaid_2.md
│       └── ...
│
└── docs/
    └── architecture.md
```

## Setup
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Set your API keys as environment variables (see `src/config.py`).
3. Run the pipeline from the notebook or as a script.

## Requirements
- Python 3.8+
- DSPy
- pydantic
- requests
- beautifulsoup4
- pandas
- lxml

## License
MIT
