"""List exercise locations and existing solution links using the checked-out LaTeX."""
import argparse
import re
import urllib.parse
from collections import Counter
from pathlib import Path

root = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("volume", help="e.g. GTM040")
args = parser.parse_args()
book = args.volume
source = root / "ConvertedLatex(EN)" / book
if not re.fullmatch(r"GTM\d{3}(?:-[12])?", book) or not (source / "main.tex").exists():
    parser.error("Unknown volume")
linked = Counter()
files = list((root / "Solutions" / book).rglob("*.markdown"))
for f in files:
    for link in set(re.findall(r'\]\(([^)]+\.tex)(?:#[^)]*)?\)', f.read_text(encoding="utf-8"))):
        linked[Path(urllib.parse.unquote(link)).name] += 1
print(f"{book} has {len(files)} primary solution files. Match labels manually across adjacent files.")
print("Source in main.tex order | solution files linking here | candidate line numbers")
main = (source / "main.tex").read_text(encoding="utf-8")
for part in re.findall(r'\\input\{(chapters/[^}]+)\}', main):
    path = source / (part if part.endswith(".tex") else part + ".tex")
    lines = path.read_text(encoding="utf-8").splitlines()
    hits = [str(i) for i, line in enumerate(lines, 1)
            if not line.lstrip().startswith("%") and
            re.search(r'\\begin\{exercise\}|\b(?:Exercises?|Problems?)\b', line, re.I)]
    if hits or linked[path.name]:
        print(f"{path.name} | {linked[path.name]} | {', '.join(hits)}")
