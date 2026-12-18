"""Layer 3 - RAG: ingest.

Builds two things from the collection in data/raw/:
1. A PARSED PROTOCOL: the full stenographic protocol is split into speeches
   (speaker, party, time, words, number of interjection markers) and saved as
   data/processed/protocol_turns.json  -> used for the structured lookup.
2. A VECTOR INDEX (ChromaDB) of
   - the protocol speeches (chunked, with speaker/party metadata), and
   - the reference material in data/raw/ (language guides, example protocols).

Usage:  python src/03_rag/ingest.py [path/to/protocol.pdf]
Default protocol: the 101st session (14.10.2026, Goldankauf) in
data/raw/stenographic_protocols/ (file id ...20_55_23_01033634).
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RAW = ROOT / "data" / "raw"
PROTOCOL_DIR = RAW / "stenographic_protocols"
PROCESSED = ROOT / "data" / "processed"
DB_DIR = PROCESSED / "chroma_db"
TURNS_JSON = PROCESSED / "protocol_turns.json"
DEFAULT_PROTOCOL_ID = "20_55_23_01033634"

EMBED_MODEL = "paraphrase-multilingual-MiniLM-L12-v2"   # multilingual, handles German
CHUNK_SIZE = 1200      # characters
OVERLAP = 200          # characters

# speaker header, e.g. "20.56 Abgeordneter Peter Wurm (FPÖ):"
SPK = re.compile(r'(?:RN/(\d+(?:\.\d)?)\s+)?(\d{1,2}\.\d{2})\s+'
                 r'((?:Präsident(?:in)?|Abgeordnete[rn]?|Bundesminister(?:in)?|Staatssekretär(?:in)?)\b[^:()]{0,90}?)'
                 r'\s*(?:\(([^)]{1,30})\))?:')
# interjection markers inside a speech
INTJ = re.compile(r'Zwischenrufe? (?:bei|des|der|von)|\(Abg\. [^)]{1,60}?:|Ruf(?:e)? bei')
PAGE_HEADER = re.compile(r'Nationalrat \| \d+\. Sitzung \|[^\n]*\n')


def read_text(path):
    path = Path(path)
    if path.suffix.lower() == ".pdf":
        from pypdf import PdfReader
        return "\n".join((p.extract_text() or "") for p in PdfReader(str(path)).pages)
    return path.read_text(encoding="utf-8", errors="ignore")


def parse_turns(raw):
    """Split a protocol text into speeches."""
    t = re.sub(r"\s+", " ", PAGE_HEADER.sub(" ", raw))
    ms = list(SPK.finditer(t))
    turns = []
    for i, m in enumerate(ms):
        seg = t[m.start(): ms[i + 1].start() if i + 1 < len(ms) else len(t)]
        turns.append({
            "index": i,
            "id": f"T{i:03d}",
            "rn": m.group(1) or "",
            "time": m.group(2),
            "speaker": m.group(3).strip(),
            "party": m.group(4) or "",
            "words": len(seg.split()),
            "n_interjection_markers": len(INTJ.findall(seg)),
            "text": seg,
        })
    return turns


def chunk(text, size=CHUNK_SIZE, overlap=OVERLAP):
    text = " ".join(text.split())
    step = size - overlap
    return [text[i:i + size] for i in range(0, len(text), step) if text[i:i + size].strip()]


def find_protocol(arg=None):
    if arg:
        return Path(arg)
    cands = sorted(PROTOCOL_DIR.glob("*.pdf")) + sorted(PROTOCOL_DIR.glob("*.txt"))
    for c in cands:
        if DEFAULT_PROTOCOL_ID in c.name:
            return c
    if cands:
        print(f"WARNING: protocol {DEFAULT_PROTOCOL_ID} not found, using {cands[0].name}")
        return cands[0]
    sys.exit(f"No protocol found in {PROTOCOL_DIR}. Pass a path: python src/03_rag/ingest.py file.pdf")


def main():
    import chromadb
    from sentence_transformers import SentenceTransformer

    protocol = find_protocol(sys.argv[1] if len(sys.argv) > 1 else None)
    print("Protocol:", protocol.name)
    turns = parse_turns(read_text(protocol))
    print(f"Parsed {len(turns)} speeches")

    PROCESSED.mkdir(parents=True, exist_ok=True)
    slim = turns   # text is kept: query.py builds the CONTEXT from it
    TURNS_JSON.write_text(json.dumps({"protocol": protocol.name, "turns": slim},
                                     ensure_ascii=False, indent=1), encoding="utf-8")

    ids, docs, metas = [], [], []
    for t in turns:                                    # 1) protocol speeches
        for j, c in enumerate(chunk(t["text"])):
            ids.append(f"protocol-{t['index']}-c{j}")
            docs.append(c)
            metas.append({"source": protocol.name, "kind": "protocol",
                          "speaker": t["speaker"], "party": t["party"], "turn": t["index"]})
    for f in sorted(RAW.iterdir()):                    # 2) reference material
        if f.suffix.lower() not in {".pdf", ".txt"} or f.name.startswith("milestone3_excerpt"):
            continue
        for j, c in enumerate(chunk(read_text(f))):
            ids.append(f"ref-{f.name}-c{j}")
            docs.append(c)
            metas.append({"source": f.name, "kind": "reference", "speaker": "", "party": "", "turn": -1})
        print("read", f.name)

    model = SentenceTransformer(EMBED_MODEL)
    emb = model.encode(docs, show_progress_bar=True).tolist()
    DB_DIR.mkdir(parents=True, exist_ok=True)
    client = chromadb.PersistentClient(path=str(DB_DIR))
    try:
        client.delete_collection("collection")
    except Exception:
        pass
    col = client.create_collection("collection")
    for i in range(0, len(ids), 500):
        col.add(ids=ids[i:i + 500], documents=docs[i:i + 500],
                embeddings=emb[i:i + 500], metadatas=metas[i:i + 500])
    print(f"Done: {len(docs)} chunks (size {CHUNK_SIZE}, overlap {OVERLAP}), embedding model {EMBED_MODEL}")
    print(f"Index: {DB_DIR}\nParsed protocol: {TURNS_JSON}")


if __name__ == "__main__":
    main()
