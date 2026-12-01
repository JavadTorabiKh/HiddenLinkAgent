"""Measure runtime and memory footprint of the agent."""
import time
import tracemalloc
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))

from core.graph import load_graph
from core.pathfinder import find_connections


def run() -> None:
    tracemalloc.start()
    t0 = time.perf_counter()

    g = load_graph("data/entities.json")
    paths = find_connections(g, "gypsum", "ceramic_cup")

    elapsed = (time.perf_counter() - t0) * 1000
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    print(f"Paths found : {len(paths)}")
    print(f"Runtime     : {elapsed:.2f} ms")
    print(f"Peak memory : {peak / 1024:.1f} KB")


if __name__ == "__main__":
    run()