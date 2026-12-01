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
import textwrap

from .crawl import load_pages

_HEADING = re.compile(r"^(#{1,6})\s+(.*)$")
_FENCE = re.compile(r"^```")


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
        most ~max_chars, each piece keeping the same breadcrumb.
      * Chunk text = breadcrumb + "\\n\\n" + body. Use _chunk() to build the dict.
    """
    if max_chars < 1:
        raise ValueError("max_chars must be positive")
    chunks, path, paragraphs = [], [], []
    length = 0

    def flush() -> None:
        nonlocal length
        if paragraphs:
            crumb = " > ".join([page["title"], *(name for _, name in path)])
            body = "\n\n".join(paragraphs)
            chunks.append(_chunk(page, len(chunks), crumb, crumb + "\n\n" + body))
            paragraphs.clear()
            length = 0

    for level, block in _blocks(page["markdown"]):
        if level:
            flush()
            while path and path[-1][0] >= level:
                path.pop()
            if level > 1:
                path.append((level, block))
            continue
        pieces = [block]
        if len(block) > max_chars and not _FENCE.match(block.lstrip()):
            pieces = textwrap.wrap(block, width=max_chars, replace_whitespace=False)
        for piece in pieces:
            if paragraphs and length + 2 + len(piece) > max_chars:
                flush()
            length += len(piece) + (2 if paragraphs else 0)
            paragraphs.append(piece)
    flush()
    return chunks


def _blocks(markdown: str):
    """Yield (heading level, title) or (0, paragraph/code block) in reading order."""
    lines = []
    fence = ""
    for line in markdown.splitlines():
        if fence:
            lines.append(line)
            if re.fullmatch(re.escape(fence) + r"`*\s*", line.strip()):
                yield 0, "\n".join(lines)
                lines = []
                fence = ""
            continue
        heading = _HEADING.match(line)
        marker = re.match(r"^(`{3,})", line.lstrip())
        if heading or marker or not line.strip():
            if lines:
                yield 0, "\n".join(lines).strip()
                lines = []
            if heading:
                yield len(heading[1]), heading[2].strip()
            elif marker:
                fence = marker[1]
                lines = [line]
        else:
            lines.append(line)
    if lines:
        yield 0, "\n".join(lines).strip()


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
