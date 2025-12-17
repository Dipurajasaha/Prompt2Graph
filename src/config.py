"""
Configuration constants and canonical ontology for the LLM Knowledge Graph pipeline.
"""
import os

# Chunk size for LLM-safe text splitting
CHUNK_SIZE = 2000

# Canonical tag ontology (extend as needed)
TAG_ONTOLOGY = [
    "Drug", "Disease", "Gene", "Protein", "Chemical", "Process", "Location", "Person", "Organization", "Event", "Concept"
]

# Environment variable names for API keys
LONGCAT_API_KEY_ENV = "LONGCAT_API_KEY"

# Data paths
DATA_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "data"))
INTERMEDIATE_DIR = os.path.join(DATA_DIR, "intermediate")
FINAL_DIR = os.path.join(DATA_DIR, "final")
