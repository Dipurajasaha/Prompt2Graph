# Architecture Overview

## Pipeline Stages

1. **Ingestion**: Scrapes and cleans text from a list of URLs.
2. **Entity Extraction**: Uses DSPy to extract entities and assign canonical tag types.
3. **Deduplication**: Collapses semantically identical entities using LLM confidence loops.
4. **Relationship Extraction**: Extracts and validates relationships between entities.
5. **Output Generation**: Produces Mermaid diagrams and a structured tags.csv file.

## Key Design Principles
- **Separation of Concerns**: Each module handles a distinct pipeline stage.
- **Environment Security**: API keys are loaded from environment variables only.
- **Extensibility**: Ontology and chunk size are easily configurable.
- **Robustness**: Handles web scraping failures and LLM rate limits gracefully.

## File Structure
See README.md for a detailed file/folder breakdown.
