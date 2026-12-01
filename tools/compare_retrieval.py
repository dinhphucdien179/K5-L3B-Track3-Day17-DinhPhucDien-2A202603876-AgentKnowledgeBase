"""Collect observations for the chunking and GraphRAG checkpoints.

From the repository root:
    conda run -n AI20k python -m tools.compare_retrieval chunks --ids q01,q06,q10,q11,q14
    EMBED_MODEL= conda run -n AI20k python -m tools.compare_retrieval graph --ids q11 --answers

Each line of output is a JSON observation. The chunks experiment uses BM25 only.
The graph experiment uses the built graph and the lab's retrieval configuration.
With --answers it also requests an answer for each cutoff setting.
"""
from __future__ import annotations

import argparse
import json
from math import inf
from unittest.mock import patch

from kb.benchmark import load_questions
from kb.chunking import build_chunks
from kb.crawl import load_pages
from kb.retriever import Retriever


def compare_chunks(questions: list[dict]) -> None:
    pages = load_pages()
    for strategy in ("fixed", "heading"):
        retriever = Retriever(build_chunks(strategy, pages), use_embeddings=False)
        for question in questions:
            hits = retriever.search(question["question"], k=6)
            row = {
                "id": question["id"],
                "strategy": strategy,
                "ranked_chunks": [hit["id"] for hit in hits],
                "gold_pages": question["gold_pages"],
                "matched_gold_pages": sorted(set(question["gold_pages"]) & {hit["slug"] for hit in hits}),
            }
            print(json.dumps(row, ensure_ascii=False))


def compare_hubs(questions: list[dict], include_answers: bool) -> None:
    from kb import graph_rag
    from kb.flat_rag import generate

    graph = graph_rag.graph()
    for question in questions:
        query = question["question"]
        seeds = graph_rag.seeds(query, graph)
        for cutoff in (graph_rag.HUB_DEGREE, None):
            # Both walks use the same graph and seeds. Only expand reads this setting.
            with patch.object(graph_rag, "HUB_DEGREE", inf if cutoff is None else cutoff):
                nodes, edges = graph_rag.expand(graph, seeds, hops=2)
            context, pages = graph_rag.textualize(graph, query, nodes, edges)
            row = {
                "id": question["id"],
                "hub_cutoff": cutoff,
                "seeds": seeds,
                "nodes": len(nodes),
                "edges": len(edges),
                "visited_pages": sorted(node.removeprefix("page:") for node in nodes if node.startswith("page:")),
                "context_pages": pages,
            }
            if include_answers:
                row["answer"] = generate(query, context)
            print(json.dumps(row, ensure_ascii=False))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("experiment", choices=("chunks", "graph"))
    parser.add_argument("--ids", required=True, help="comma-separated IDs from data/questions.json")
    parser.add_argument("--answers", action="store_true", help="ask the generator for both graph answers")
    args = parser.parse_args()
    if args.answers and args.experiment != "graph":
        parser.error("--answers applies to the graph experiment")

    questions = {question["id"]: question for question in load_questions()}
    ids = list(dict.fromkeys(value.strip() for value in args.ids.split(",")))
    for question_id in ids:
        if question_id not in questions:
            parser.error(f"unknown question ID: {question_id!r}")
    selected = [questions[question_id] for question_id in ids]
    if args.experiment == "chunks":
        compare_chunks(selected)
    else:
        compare_hubs(selected, args.answers)


if __name__ == "__main__":
    main()
