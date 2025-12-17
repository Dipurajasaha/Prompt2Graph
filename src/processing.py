"""
Core pipeline logic: chunking, entity extraction, deduplication, and relationship extraction.
"""
import time
from typing import List, Dict, Any
from pydantic import BaseModel, Field
import dspy
from .config import CHUNK_SIZE, TAG_ONTOLOGY
from .llm import lm

# --- Pydantic Models ---
class EntityWithAttr(BaseModel):
    entity: str = Field(description="the named entity")
    attr_type: str = Field(description="semantic type (e.g. Drug, Disease)")

# --- DSPy Signatures ---
class ExtractEntities(dspy.Signature):
    paragraph: str = dspy.InputField()
    entities: List[EntityWithAttr] = dspy.OutputField()

class DeduplicateEntities(dspy.Signature):
    items: List[str] = dspy.InputField()
    deduplicated: List[str] = dspy.OutputField()
    confidence: float = dspy.OutputField()

class ExtractRelations(dspy.Signature):
    text: str = dspy.InputField()
    entities: List[str] = dspy.InputField()
    triples: List[tuple] = dspy.OutputField()

# --- Predictors ---
extractor = dspy.Predict(ExtractEntities)
dedup_predictor = dspy.Predict(DeduplicateEntities)
relation_extractor = dspy.Predict(ExtractRelations)

# --- Chunking ---
def chunk_text(text: str, max_chars: int = CHUNK_SIZE) -> List[str]:
    return [text[i:i+max_chars] for i in range(0, len(text), max_chars)]

# --- Entity Extraction ---
def extract_entities_from_doc(text: str) -> List[EntityWithAttr]:
    entities = []
    for chunk in chunk_text(text):
        try:
            result = extractor(paragraph=chunk)
            entities.extend(result.entities)
        except Exception:
            continue
    return entities

# --- Deduplication ---
def deduplicate_with_llm(items: List[str], target_confidence: float = 0.9) -> List[str]:
    while True:
        try:
            pred = dedup_predictor(items=items)
            if pred.confidence >= target_confidence:
                return list(dict.fromkeys(pred.deduplicated))
        except Exception as e:
            if "429" in str(e) or "rate_limit" in str(e).lower():
                time.sleep(15)
            else:
                raise e

# --- Relationship Extraction ---
def extract_valid_relationships(text: str, entity_list: List[str]) -> List[tuple]:
    while True:
        try:
            pred = relation_extractor(text=text, entities=entity_list)
            raw_triples = pred.triples
            break
        except Exception as e:
            if "429" in str(e) or "rate_limit" in str(e).lower():
                time.sleep(15)
            else:
                raise e
    entity_set = {e.strip().lower() for e in entity_list}
    validated_triples = []
    for triple in raw_triples:
        if not isinstance(triple, (list, tuple)) or len(triple) != 3:
            continue
        if not all(isinstance(x, str) for x in triple):
            continue
        src, rel, tgt = triple
        if src.strip().lower() in entity_set and tgt.strip().lower() in entity_set:
            validated_triples.append((src.strip(), rel.strip()[:40], tgt.strip()))
    return validated_triples
