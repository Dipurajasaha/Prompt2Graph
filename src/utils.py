"""
Validation and helper functions for the pipeline.
"""
from typing import List, Tuple

def validate_triples(triples: List[Tuple[str, str, str]], entity_list: List[str]) -> List[Tuple[str, str, str]]:
    entity_set = {e.lower() for e in entity_list}
    return [
        (s, r[:40], t)
        for s, r, t in triples
        if s.lower() in entity_set and t.lower() in entity_set
    ]
