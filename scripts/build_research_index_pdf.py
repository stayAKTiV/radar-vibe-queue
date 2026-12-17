#!/usr/bin/env python3
"""Build docs/research/agentopedia-research-index.pdf from the source registry.

Dependency-free: writes a small PDF using the base-14 Helvetica fonts, so no
font is embedded and the file stays small. Run after
scripts/build_agentopedia_registries.py.
"""
import json
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REG = ROOT / "agentopedia"
OUT = ROOT / "docs" / "research" / "agentopedia-research-index.pdf"

PAGE_W, PAGE_H = 595, 842  # A4 points
MARGIN = 40
LINE = 11.5


def esc(s):
    return s.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")


def wrap(text, width_chars):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        if len(cur) + len(w) + 1 <= width_chars:
            cur = (cur + " " + w).strip()
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines or [""]


def build():
    import sys
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import agentopedia_registry as REGISTRY
    sources = REGISTRY.load_sources()
    families = json.loads((REG / "FAMILIES.json").read_text(encoding="utf-8"))["families"]
    verified = max(s["last_verified"] for s in sources)

    by_family = {}
    for s in sources:
        for d in s["disciplines"]:
            by_family.setdefault(d, []).append(s)

    # (text, font, size, indent)
    blocks = [
        ("Agentopedia research index", "F2", 18, 0),
        (f"Verification date: {verified}   Records: {len(sources)}", "F1", 9, 0),
        ("Machine-readable registry: agentopedia/SOURCE-REGISTRY.json", "F1", 9, 0),
        ("Redistribution policy: metadata and links only; no source text is redistributed.", "F1", 9, 0),
        ("Every canonical URL was requested on the verification date. A PDF link is shown only where the URL itself returned application/pdf.", "F1", 9, 0),
        ("", "F1", 9, 0),
    ]
    for f in families:
        rows = by_family.get(f["id"])
        if not rows:
            continue
        blocks.append((f["id"], "F2", 12, 0))
        for s in rows:
            title = s["title"]
            blocks.append((f"{s['id']}  |  {title}", "F1", 8.5, 0))
            meta = f"{s['author_or_organization']}  |  {s['resource_type']}  |  {s['publication_or_version']}"
            blocks.append((meta, "F1", 7.5, 10))
            blocks.append((s["canonical_url"], "F1", 7.5, 10))
            if s["direct_pdf_url"]:
                blocks.append((f"PDF: {s['direct_pdf_url']}", "F1", 7.5, 10))
            blocks.append((s["agent_learning_summary"], "F1", 7.5, 10))
            blocks.append(("", "F1", 7.5, 0))
        blocks.append(("", "F1", 9, 0))

    pages, cur, y = [], [], PAGE_H - MARGIN
    for text, font, size, indent in blocks:
        width = int((PAGE_W - 2 * MARGIN - indent) / (size * 0.5))
        for line in wrap(text, max(width, 20)) if text else [""]:
            if y < MARGIN + LINE:
                pages.append(cur)
                cur, y = [], PAGE_H - MARGIN
            cur.append((line, font, size, indent, y))
            y -= LINE if size >= 9 else LINE - 2
    if cur:
        pages.append(cur)

    objs = []

    def add(body):
        objs.append(body)
        return len(objs)

    font1 = add("<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>")
    font2 = add("<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold >>")
    pages_id = len(objs) + 1
    add("")  # placeholder for pages object
    page_ids = []
    for page in pages:
        stream = ["BT"]
        for line, font, size, indent, yy in page:
            stream.append(f"/{font} {size} Tf 1 0 0 1 {MARGIN + indent} {yy:.1f} Tm ({esc(line)}) Tj")
        stream.append("ET")
        data = zlib.compress("\n".join(stream).encode("latin-1", "replace"), 9)
        content_id = add(
            f"<< /Length {len(data)} /Filter /FlateDecode >>\nstream\n"
            + data.decode("latin-1") + "\nendstream"
        )
        page_id = add(
            f"<< /Type /Page /Parent {pages_id} 0 R /MediaBox [0 0 {PAGE_W} {PAGE_H}] "
            f"/Resources << /Font << /F1 {font1} 0 R /F2 {font2} 0 R >> >> /Contents {content_id} 0 R >>"
        )
        page_ids.append(page_id)
    objs[pages_id - 1] = f"<< /Type /Pages /Kids [{' '.join(f'{p} 0 R' for p in page_ids)}] /Count {len(page_ids)} >>"
    catalog_id = add(f"<< /Type /Catalog /Pages {pages_id} 0 R >>")

    out = bytearray(b"%PDF-1.4\n")
    offsets = [0]
    for i, body in enumerate(objs, start=1):
        offsets.append(len(out))
        out += f"{i} 0 obj\n{body}\nendobj\n".encode("latin-1", "replace")
    xref = len(out)
    out += f"xref\n0 {len(objs) + 1}\n".encode()
    out += b"0000000000 65535 f \n"
    for off in offsets[1:]:
        out += f"{off:010d} 00000 n \n".encode()
    out += (
        f"trailer\n<< /Size {len(objs) + 1} /Root {catalog_id} 0 R >>\nstartxref\n{xref}\n%%EOF\n"
    ).encode()
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_bytes(bytes(out))
    print(f"wrote {OUT} ({len(out)} bytes, {len(pages)} pages)")


if __name__ == "__main__":
    build()
