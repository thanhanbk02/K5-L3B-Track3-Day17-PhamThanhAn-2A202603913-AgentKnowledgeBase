"""Offline Checkpoint 2: compare BM25 top-k chunks for fixed and heading strategies.

    python -m tools.compare_chunking

Select questions by type/file order, not by gold pages or observed scores. Gold pages
are used only after retrieval to evaluate source coverage. No LLM or embedding calls.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from kb import config, llm
from kb.chunking import build_chunks
from kb.crawl import load_pages
from kb.flat_rag import format_chunks
from kb.retriever import Retriever


def sample_questions(questions: list[dict], count: int = 6) -> list[dict]:
    selected: set[str] = set()
    seen_types: set[str] = set()
    for question in questions:
        kind = question["type"]
        if kind != "unanswerable" and kind not in seen_types and len(selected) < count:
            selected.add(question["id"])
            seen_types.add(kind)
    for question in questions:
        if len(selected) >= count:
            break
        if question["type"] != "unanswerable":
            selected.add(question["id"])
    return [question for question in questions if question["id"] in selected]


def compare(k: int = 6) -> dict:
    if k <= 0:
        raise ValueError("k must be positive")
    questions = json.loads((config.DATA / "questions.json").read_text(encoding="utf-8"))
    pages = load_pages()
    retrievers = {strategy: Retriever(build_chunks(strategy, pages=pages), use_embeddings=False)
                  for strategy in ("fixed", "heading")}
    rows = []
    for question in sample_questions(questions):
        # Retrieval receives the question text only, never expected answers/gold pages.
        hits = {strategy: retriever.search(question["question"], k)
                for strategy, retriever in retrievers.items()}
        gold = set(question["gold_pages"])
        if not gold:
            raise ValueError("An answerable sample question has no gold pages")
        row = {key: question[key] for key in ("id", "type", "question")}
        row["gold_pages"] = sorted(gold)
        for strategy, chunks in hits.items():
            retrieved = list(dict.fromkeys(chunk["slug"] for chunk in chunks))
            matched = gold.intersection(retrieved)
            context = format_chunks(chunks)
            row[strategy] = {
                "top_chunks": [{key: chunk[key] for key in ("rank", "id", "slug", "breadcrumb")}
                               for chunk in chunks],
                "pages": retrieved,
                "matched_gold_pages": sorted(matched),
                "missing_gold_pages": sorted(gold - matched),
                "any_gold": bool(matched),
                "all_gold": gold.issubset(retrieved),
                "page_recall": len(matched) / len(gold),
                "context_chars": len(context),
                "context_tokens_approx": llm.approx_tokens(context),
            }
        rows.append(row)
    aggregate = {}
    for strategy in retrievers:
        values = [row[strategy] for row in rows]
        aggregate[strategy] = {
            "any_gold_hits": sum(value["any_gold"] for value in values),
            "all_gold_hits": sum(value["all_gold"] for value in values),
            "mean_page_recall": sum(value["page_recall"] for value in values) / max(1, len(values)),
        }
    return {
        "selection": "first answerable question of each type, then fill to six in file order",
        "retrieval": "BM25 only; embeddings disabled; no answer generation",
        "top_k_chunks": k,
        "page_count": len(pages),
        "chunk_counts": {strategy: len(retriever.chunks) for strategy, retriever in retrievers.items()},
        "bm25_parameters": {"k1": retrievers["fixed"].bm25.k1, "b": retrievers["fixed"].bm25.b},
        "question_count": len(rows),
        "aggregate": aggregate,
        "rows": rows,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--k", type=int, default=6, help="Number of chunks per question/strategy")
    parser.add_argument("--output", type=Path, default=config.OUT / "stage6_chunking_comparison.json")
    args = parser.parse_args()
    if args.k <= 0:
        parser.error("--k must be positive")
    result = compare(args.k)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"BM25 only, top-{args.k} chunks; {result['page_count']} pages; {result['chunk_counts']}")
    print("id   type             fixed gold   heading gold   context tokens approx (fixed/heading)")
    for row in result["rows"]:
        fixed, heading = row["fixed"], row["heading"]
        total = len(row["gold_pages"])
        print(f"{row['id']:4} {row['type']:16} {len(fixed['matched_gold_pages'])}/{total:<10} "
              f"{len(heading['matched_gold_pages'])}/{total:<13} "
              f"{fixed['context_tokens_approx']}/{heading['context_tokens_approx']}")
    print(json.dumps(result["aggregate"], ensure_ascii=False, indent=2))
    print(f"Saved: {args.output}")


if __name__ == "__main__":
    main()
