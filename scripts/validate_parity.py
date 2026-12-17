#!/usr/bin/env python3
"""Validator paritas eksak (SHA-256, byte/baris/karakter, diff, DOM & marker)."""
import argparse, difflib, hashlib, re, sys, tempfile
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

class IdCollector(HTMLParser):
    def __init__(self):
        super().__init__(); self.ids = set()
    def handle_starttag(self, tag, attrs):
        for k, v in attrs:
            if k == "id" and v: self.ids.add(v)

def label_path(p: Path) -> str:
    try: return p.resolve().relative_to(ROOT).as_posix()
    except ValueError: return p.name

def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()

def norm_text(raw: bytes) -> str:
    return raw.decode("utf-8-sig", errors="replace").replace("\r\n", "\n").replace("\r", "\n")

def collect_ids(text: str) -> set:
    parser = IdCollector(); parser.feed(text); return parser.ids
MARKERS = [
    "PRESET_V21", "PASAR_HUJAN_PRESET", "buildWarungScenario", "buildRumahScenario",
    "addInkOvershootBox", "updateMultiPins", "speakIndonesian", "CanvasTexture",
    "MeshPhysicalMaterial", "EdgesGeometry", "LIGHT_PHASES", "disposeTree",
    "resolvePinCollisions", "speechSynthesis",
]
def run_check():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ref", default=str(ROOT / "reference/Unified_AAPE_v2.1.html"))
    ap.add_argument("--proto", default=str(ROOT / "index.html"))
    ap.add_argument("--out", default=str(ROOT / "PARITY_REPORT.md"))
    ap.add_argument("--diff-out", default="")
    args = ap.parse_args()
    p_ref, p_proto = Path(args.ref).expanduser(), Path(args.proto).expanduser()
    for p in (p_ref, p_proto):
        if not p.is_file() or p.stat().st_size == 0: sys.exit(f"[ERR] File hilang/kosong: {p}")
    raw_a, raw_b = p_ref.read_bytes(), p_proto.read_bytes()
    txt_a, txt_b = norm_text(raw_a), norm_text(raw_b)
    lines_a, lines_b = txt_a.splitlines(), txt_b.splitlines()
    line_ratio = difflib.SequenceMatcher(None, lines_a, lines_b, autojunk=False).ratio() * 100.0
    aj = max(len(txt_a), len(txt_b)) > 40000
    sm_char = difflib.SequenceMatcher(None, txt_a, txt_b, autojunk=aj)
    if max(len(txt_a), len(txt_b)) <= 120000:
        char_ratio, char_lbl = sm_char.ratio() * 100.0, f"SequenceMatcher, autojunk={aj}"
    else:
        char_ratio, char_lbl = sm_char.quick_ratio() * 100.0, "quick_ratio (>120KB)"
    ca, cb = Counter(re.findall(r"\w+|[^\w\s]", txt_a)), Counter(re.findall(r"\w+|[^\w\s]", txt_b))
    union_n = sum((ca | cb).values())
    tok_ratio = (sum((ca & cb).values()) / union_n * 100.0) if union_n else 100.0
    udiff = list(difflib.unified_diff(lines_a, lines_b, fromfile=label_path(p_ref), tofile=label_path(p_proto), lineterm=""))
    added = sum(1 for ln in udiff if ln.startswith("+") and not ln.startswith("+++"))
    removed = sum(1 for ln in udiff if ln.startswith("-") and not ln.startswith("---"))
    diff_path = Path(args.diff_out).expanduser() if args.diff_out else Path(tempfile.gettempdir()) / "jc3d_parity.diff"
    diff_path.parent.mkdir(parents=True, exist_ok=True)
    diff_path.write_text("\n".join(udiff) + "\n", encoding="utf-8")
    ids_a, ids_b = collect_ids(txt_a), collect_ids(txt_b)
    same_raw, same_norm = raw_a == raw_b, txt_a == txt_b
    idx, mb = ROOT / "index.html", ROOT / "master-base/index.html"
    mb_stat = "tidak ditemukan"
    if idx.is_file() and mb.is_file():
        mb_stat = "IDENTIK" if sha256_bytes(idx.read_bytes()) == sha256_bytes(mb.read_bytes()) else "BERBEDA"
    ha, hb = sha256_bytes(raw_a), sha256_bytes(raw_b)
    only_a, only_b = sorted(ids_a - ids_b), sorted(ids_b - ids_a)
    only_a_s = ", ".join("`" + x + "`" for x in only_a) or "-"
    only_b_s = ", ".join("`" + x + "`" for x in only_b) or "-"
    out = [
        "# PARITY REPORT — 02jadikancerita-3d", "",
        f"- **Referensi:** `{label_path(p_ref)}` ({len(raw_a)} B | {len(lines_a)} baris | {len(txt_a)} kar)",
        f"- **SHA-256 Referensi:** `{ha}`",
        f"- **Prototipe:** `{label_path(p_proto)}` ({len(raw_b)} B | {len(lines_b)} baris | {len(txt_b)} kar)",
        f"- **SHA-256 Prototipe:** `{hb}`",
        f"- **Exact match (raw):** `{'YA (100%)' if same_raw else 'TIDAK'}` | **LF-norm:** `{'YA' if same_norm else 'TIDAK'}`",
        f"- **Sinkron `index.html` vs `master-base/index.html`:** `{mb_stat}`",
        f"- **Kemiripan baris (`SequenceMatcher`, autojunk=False):** **{line_ratio:.2f}%**",
        f"- **Kemiripan karakter ({char_lbl}):** **{char_ratio:.2f}%**",
        f"- **Kemiripan token kode (multiset Jaccard):** **{tok_ratio:.2f}%**",
        f"- **Unified diff baris:** `+{added}` / `-{removed}` (file: `{diff_path}`)",
        f"- **DOM ID:** bersama `{len(ids_a & ids_b)}` | hanya ref `{len(only_a)}` | hanya proto `{len(only_b)}`",
        f"- **Hanya di ref:** {only_a_s}",
        f"- **Hanya di proto:** {only_b_s}", "",
        "## Marker Kunci (Kata Utuh)", "| Marker | Ref | Proto |", "| :--- | :---: | :---: |",
    ]
    for mk in MARKERS:
        pat = r"\b" + re.escape(mk) + r"\b"
        out.append(f"| `{mk}` | {len(re.findall(pat, txt_a))} | {len(re.findall(pat, txt_b))} |")
    Path(args.out).write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"[PARITY] raw={same_raw} line={line_ratio:.2f}% char={char_ratio:.2f}% tok={tok_ratio:.2f}% (+{added}/-{removed})")
if __name__ == "__main__":
    run_check()
