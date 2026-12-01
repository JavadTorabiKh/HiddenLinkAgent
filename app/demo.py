"""Streamlit demo for HiddenLinkAgent."""
import sys
from pathlib import Path

import streamlit as st

# Make core importable when running from the app folder
sys.path.append(str(Path(__file__).resolve().parents[1]))

from core.graph import load_graph
from core.pathfinder import find_connections, path_to_sentence
from core.verifier import _load_evidence, verify_path

st.set_page_config(page_title="HiddenLinkAgent", page_icon="🔗")
st.title("🔗 HiddenLinkAgent")
st.caption("Discover hidden industrial links between two entities.")

g = load_graph("data/entities.json")
corpus = _load_evidence()

nodes = sorted(g.nodes)
source = st.selectbox("Source", nodes, index=nodes.index("gypsum"))
target = st.selectbox("Target", nodes, index=nodes.index("ceramic_cup"))

if st.button("Find connections"):
    paths = find_connections(g, source, target)
    if not paths:
        st.warning("No connection found.")
    for i, path in enumerate(paths, 1):
        supported = verify_path(g, path, corpus)
        badge = "✅ verified" if supported else "⚠️ unverified"
        st.markdown(f"**Path {i}** — {badge}")
        st.code(path_to_sentence(g, path), language="text")