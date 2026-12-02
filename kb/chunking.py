"""Part 2a — Chunking.

Two strategies so you can *measure* the difference in the benchmark:

  fixed    - sliding window of N characters (the naive baseline, provided)
  heading  - one chunk per markdown section, prefixed with a breadcrumb
             "Page title > H2 > H3" so a chunk still makes sense out of context (you write it)

Every chunk is a dict:
    {"id": "graph-nexus-features-pdf-export#3", "slug": ..., "title": ..., "section": ...,
     "breadcrumb": "PDF Export > Dependencies", "text": "PDF Export > Dependencies\n\nNone. ..."}
"""
from __future__ import annotations

import re

from .crawl import load_pages

_HEADING = re.compile(r"^(#{1,6})\s+(.*)$")
_FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")


def fixed_chunks(page: dict, size: int = 1200, overlap: int = 200) -> list[dict]:
    """Naive baseline: cut the page body every `size` characters with `overlap`."""
    body = page["markdown"]
    out, start, i = [], 0, 0
    while start < len(body):
        text = body[start:start + size]
        out.append(_chunk(page, i, page["title"], text))
        i += 1
        start += size - overlap
    return out


def heading_chunks(page: dict, max_chars: int = 2000) -> list[dict]:
    """One chunk per section, text prefixed with its breadcrumb.

    Rules:
      * A heading line (`## Foo`) starts a new section. Lines inside ``` code fences are
        never headings (code comments often start with '#').
      * The breadcrumb is the page title followed by the *current* H2/H3/... path, e.g.
        "Combos > Arrangements > Lens". The H1 is the page title, do not repeat it.
      * Skip sections whose body (without the breadcrumb) is empty.
      * If a section is longer than `max_chars`, split it on blank lines into pieces of at
        most ~max_chars, each piece keeping the same breadcrumb. Only blank lines outside
        code fences are split points; an indivisible paragraph or code block may exceed
        the body budget (the breadcrumb is not counted).
      * Chunk text = breadcrumb + "\\n\\n" + body. Use _chunk() to build the dict.
    """
    if max_chars <= 0:
        raise ValueError("max_chars must be positive")

    out: list[dict] = []
    path: list[tuple[int, str]] = []
    block_lines: list[str] = []
    piece_blocks: list[str] = []
    piece_chars = 0
    fence = ""

    def emit_chunk() -> None:
        nonlocal piece_chars
        if not piece_blocks:
            return
        breadcrumb = " > ".join([page["title"]] + [name for _, name in path])
        body = "\n\n".join(piece_blocks)
        out.append(_chunk(page, len(out), breadcrumb, breadcrumb + "\n\n" + body))
        piece_blocks.clear()
        piece_chars = 0

    def flush_block() -> None:
        nonlocal piece_chars
        block = "".join(block_lines).strip("\r\n")
        block_lines.clear()
        if not block.strip():
            return
        added_chars = len(block) + (2 if piece_blocks else 0)
        if piece_blocks and piece_chars + added_chars > max_chars:
            emit_chunk()
        piece_chars += len(block) + (2 if piece_blocks else 0)
        piece_blocks.append(block)

    for line in page["markdown"].splitlines(keepends=True):
        marker = _FENCE.match(line)
        if marker:
            delimiter, suffix = marker.groups()
            if not fence:
                # Backtick fence info strings cannot themselves contain backticks.
                if delimiter[0] != "`" or "`" not in suffix:
                    fence = delimiter
            elif (delimiter[0] == fence[0] and len(delimiter) >= len(fence)
                  and not suffix.strip()):
                fence = ""
            block_lines.append(line)
            continue
        if fence:
            block_lines.append(line)
            continue

        heading = _HEADING.match(line.rstrip("\r\n"))
        if heading:
            # Finish the old section before changing its breadcrumb.
            flush_block()
            emit_chunk()
            level = len(heading.group(1))
            while path and path[-1][0] >= level:
                path.pop()
            if level > 1:
                path.append((level, heading.group(2).strip()))
        elif not line.strip():
            # A fenced block stays in block_lines even when it contains blank lines.
            flush_block()
        else:
            block_lines.append(line)

    flush_block()
    emit_chunk()
    return out


def _chunk(page: dict, i: int, breadcrumb: str, text: str) -> dict:
    return {"id": f"{page['slug']}#{i}", "slug": page["slug"], "title": page["title"],
            "section": page.get("section", ""), "breadcrumb": breadcrumb, "text": text}


def build_chunks(strategy: str = "heading", pages: list[dict] | None = None) -> list[dict]:
    pages = pages if pages is not None else load_pages()
    fn = heading_chunks if strategy == "heading" else fixed_chunks
    return [c for p in pages for c in fn(p)]


if __name__ == "__main__":
    for strategy in ("fixed", "heading"):
        chunks = build_chunks(strategy)
        sizes = sorted(len(c["text"]) for c in chunks)
        print(f"{strategy:8s} {len(chunks):5d} chunks, median {sizes[len(sizes) // 2]} chars, max {sizes[-1]}")
    sample = [c for c in build_chunks("heading") if c["slug"].endswith("pdf-export")][:3]
    for c in sample:
        print("\n---", c["id"], "|", c["breadcrumb"], "\n", c["text"][:300])
