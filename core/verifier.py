"""Lightweight evidence-based verification without any LLM."""
from pathlib import Path
from typing import List
import networkx as nx


def _load_evidence(folder: str = "data/evidence") -> str:
    """Concatenate all text evidence files into one lowercase corpus."""
    corpus = []
    for p in Path(folder).glob("*.txt"):
        corpus.append(p.read_text(encoding="utf-8").lower())
    return "\n".join(corpus)


def verify_path(g: nx.DiGraph, path: List[str], corpus: str) -> bool:
    """Check if the labels along a path appear in the evidence corpus.

    A path is considered supported if at least two of its labels
    (the intermediate ones) show up in the corpus.
    """
    labels = [g.nodes[n].get("label", n).lower() for n in path]
    matches = sum(1 for label in labels if label in corpus)
    return matches >= 2