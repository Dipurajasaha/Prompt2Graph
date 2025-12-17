"""
Handles output: generates Mermaid diagrams and tags.csv from processed data.
"""
import os
import csv
from typing import List, Dict, Tuple
from .config import FINAL_DIR

# --- Mermaid Generation ---
def build_mermaid(triples: List[Tuple[str, str, str]], entity_list: List[str]) -> str:
    lines = ["graph LR"]
    entity_to_id = {entity: f"N{idx+1}" for idx, entity in enumerate(entity_list)}
    for entity, node_id in entity_to_id.items():
        lines.append(f'{node_id}["{entity}"]')
    lines.append("")
    for src, rel, tgt in triples:
        if src in entity_to_id and tgt in entity_to_id:
            lines.append(f'{entity_to_id[src]} -->|{rel[:40]}| {entity_to_id[tgt]}')
    return "\n".join(lines)

# --- Write Mermaid Files ---
def write_mermaid_files(mermaid_outputs: List[Dict]):
    os.makedirs(FINAL_DIR, exist_ok=True)
    for item in mermaid_outputs:
        filename = os.path.join(FINAL_DIR, f"mermaid_{item['index']}.md")
        with open(filename, "w", encoding="utf-8") as f:
            f.write(item["mermaid"])

# --- Write CSV ---
def write_tags_csv(csv_rows: List[Dict]):
    csv_path = os.path.join(FINAL_DIR, "tags.csv")
    with open(csv_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["link", "tag", "tag_type"])
        writer.writeheader()
        writer.writerows(csv_rows)
