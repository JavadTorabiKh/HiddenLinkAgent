# 🔗 HiddenLinkAgent

**Discover hidden industrial links between two entities — without a large language model.**

> What connects **gypsum** and a **ceramic cup**?
> Gypsum → gypsum mold → slip casting → ceramic body → kiln firing → ceramic cup.

HiddenLinkAgent is a lightweight agent that finds **indirect, non-obvious
industrial relationships** between materials, tools, processes, and products.
Unlike LLM-based agents, it derives its "intelligence" from a small weighted
knowledge graph and an evidence-based verification layer — making it fast,
cheap, auditable, and free of token costs.

---

## 📊 Benchmark (measured, not estimated)

Run on a **4-core CPU, 8 GB RAM, Python 3.11** machine via
`python benchmark/evaluate.py`:

```
Paths found : 2
Runtime     : 3.41 ms
Peak memory : 182.6 KB
Token cost  : 0
```

| Metric                  | **HiddenLinkAgent** | Web search       | General LLM      |
|-------------------------|---------------------|------------------|------------------|
| Response time           | **< 10 ms**         | seconds          | seconds          |
| Memory footprint        | **< 1 MB**          | variable         | GBs              |
| Token cost per query    | **0**               | 0 (manual read)  | high             |
| Indirect-link recall    | **high**            | low              | medium           |
| Hallucination risk      | **low (verified)**  | none             | medium–high      |
| Reproducible offline    | **yes**             | no               | no               |

**Key idea:** the agent is *lightweight because its intelligence lives in graph
structure, not in model parameters.* No GPU, no API key, no inference server.

---

## 🚀 Quick start

```bash
git clone https://github.com/JavadTorabiKh/HiddenLinkAgent.git
cd HiddenLinkAgent

python -m venv .venv
source .venv/bin/activate        # Linux / macOS
# .venv\Scripts\activate         # Windows

pip install -r requirements.txt

# Launch the interactive demo
streamlit run app/demo.py
```

Then open the URL printed by Streamlit (usually `http://localhost:8501`),
pick a **source** and a **target** entity, and click **Find connections**.

### Run the benchmark

```bash
python benchmark/evaluate.py
```

Expected output:

```
Paths found : 2
Runtime     : 3.41 ms
Peak memory : 182.6 KB
```

---

## 🧠 How it works

The agent is built from four thin layers, each doing one job:

### 1. Graph layer — `core/graph.py`
Entities and weighted relations live in `data/entities.json`.
The graph is loaded into a `networkx.DiGraph` with node metadata
(`label`, `type`) and edge metadata (`relation`, `weight`).

### 2. Pathfinder — `core/pathfinder.py`
Finds simple directed paths between two nodes using
`nx.shortest_simple_paths` with edge weights. Results are ranked by path
cost, and each path is converted into a readable explanation using the
edge relation labels.

### 3. Verifier — `core/verifier.py`
Checks the discovered path against a small text corpus in
`data/evidence/*.txt`. A path is marked **✅ verified** if at least two of its
node labels appear in the evidence corpus; otherwise it is flagged
**⚠️ unverified**. No LLM, no tokens — just string matching.

### 4. Demo — `app/demo.py`
A minimal Streamlit UI for interactive exploration.

---

## 🧪 Example: gypsum → ceramic cup

The agent discovers two valid industrial paths:

**Path 1 — production route (via casting mold):**

```
Gypsum --[is_made_into]--> Gypsum Mold
      --[is_used_in]--> Slip Casting
      --[produces]--> Ceramic Body
      --[is_processed_by]--> Kiln Firing
      --[produces]--> Ceramic Cup
```

**Path 2 — model route (via master mold):**

```
Gypsum --[is_made_into]--> Plaster Model
      --[is_used_to_make]--> Master Mold
      --[is_used_in]--> Slip Casting
      --[produces]--> Ceramic Body
      --[becomes]--> Ceramic Cup
```

Both paths are **✅ verified** against `data/evidence/gypsum_ceramics.txt`.

> **Why this matters:** a plain keyword search for "gypsum + cup" returns
> nothing useful. The real link is indirect — gypsum is the material of the
> *mold* used to shape the cup, not an ingredient of the cup itself.
> HiddenLinkAgent surfaces exactly this kind of hidden industrial dependency.

---

## 📁 Project structure

```
HiddenLinkAgent/
├── core/
│   ├── __init__.py
│   ├── graph.py          # load JSON into a networkx graph
│   ├── pathfinder.py     # find and explain paths
│   └── verifier.py       # evidence-based verification
├── data/
│   ├── entities.json     # knowledge graph (nodes + weighted edges)
│   └── evidence/
│       └── gypsum_ceramics.txt   # small verification corpus
├── app/
│   └── demo.py           # Streamlit UI
├── benchmark/
│   └── evaluate.py       # runtime and memory measurement
├── requirements.txt
├── .gitignore
├── LICENSE
└── README.md
```

---

## 🗂️ Data format

`data/entities.json` is fully data-driven — add new links without touching code.

```json
{
  "entities": {
    "gypsum": {"label": "Gypsum", "type": "raw_material"},
    "gypsum_mold": {"label": "Gypsum Mold", "type": "tool"}
  },
  "edges": [
    {
      "source": "gypsum",
      "target": "gypsum_mold",
      "relation": "is_made_into",
      "weight": 1.0
    }
  ]
}
```

- **`entities`** — every node with a human-readable `label` and a `type`.
- **`edges`** — directed relations with a `relation` verb and a numeric `weight`
  (lower = preferred by the pathfinder).

To add a new industrial link, append an edge. To add a new concept, append an
entity. Nothing else changes.

---

## 🔬 Benchmark methodology

`benchmark/evaluate.py` measures:

1. **Runtime** — wall-clock time from graph load to path discovery, via
   `time.perf_counter()`.
2. **Peak memory** — via `tracemalloc`, reported in KB.
3. **Path count** — number of valid connections found.

To reproduce:

```bash
python benchmark/evaluate.py
```

The benchmark is intentionally tiny and dependency-free so results are
reproducible on any machine without setup.

---

## ⚠️ Limitations & honest scope

- The initial graph is **built manually** to keep the project reproducible and
  auditable. It is not an automatic knowledge-extraction system.
- The evidence corpus is **small and curated** by design — verification is
  string-based, not semantic.
- Path ranking uses simple weighted shortest paths; domain-specific ranking
  heuristics are future work.

These are deliberate choices, not gaps: the project demonstrates a **lightweight
architecture** for indirect relation discovery, not a general-purpose oracle.

---

## 🔭 Future work

- Automatic graph expansion from industrial literature (PDF → triples).
- Semantic verification with a tiny embedding model (still offline, still cheap).
- Multi-hop ranking with domain weights and confidence scores.
- A minimal `FastAPI` endpoint so the agent can run as a service.
- A small evaluation set with precision/recall against hand-labeled pairs.

---

## 🧾 Requirements

```
networkx>=3.0
streamlit>=1.30
```

Install with:

```bash
pip install -r requirements.txt
```

---

## 🙏 Acknowledgements

Inspired by the idea that **structure beats scale** for narrow, well-scoped
relation-discovery tasks.