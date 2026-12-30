"""Inventory images referenced by LaTeX sources. Move unused files outside the volume with --archive."""
from pathlib import Path
import argparse, json, re, shutil
from collections import Counter

def unused(book):
    texts=[]
    for folder in (book, book/'chapters'):
        for f in folder.iterdir():
            if f.suffix.lower() in {'.tex','.cls','.sty','.bib','.bst','.tikz','.def'} and f.is_file():
                texts.append(re.sub(r'(?m)(?<!\\)%.*$', '', f.read_text()))
    text='\n'.join(texts)
    if re.search(r'images/[^}\n]*#\d',text):
        raise ValueError(f'{book}: dynamic image paths need manual inspection')
    tokens=set(re.findall(r'[a-zA-Z0-9_.+-]+',text))
    files=[f for f in (book/'images').rglob('*') if f.is_file()]
    return files,[f for f in files if f.name not in tokens and f.stem not in tokens and (re.fullmatch(r'[a-f0-9]{64}',f.stem) or f.name not in text)]

def clean(book, archive=None):
    files,extra=unused(book)
    size=sum(f.stat().st_size for f in extra)
    if archive and extra:
        dest=archive/book.name
        if dest.resolve().is_relative_to(book.resolve()):raise ValueError('Archive outside the volume')
        manifest=book/'semantic_fragments_manifest.json'
        if manifest.exists():
            data=json.loads(manifest.read_text())
            dest.mkdir(parents=True,exist_ok=True)
            if not (dest/manifest.name).exists():shutil.copy2(manifest,dest/manifest.name)
        for f in extra:
            rel=f.relative_to(book)
            to=dest/rel
            to.parent.mkdir(parents=True,exist_ok=True)
            if to.exists():raise FileExistsError(to)
            shutil.move(f,to)
            if manifest.exists():data['files'].pop(rel.as_posix(),None)
        if manifest.exists():
            tmp=manifest.with_suffix('.new')
            tmp.write_text(json.dumps(data,indent=2,ensure_ascii=False)+'\n')
            tmp.replace(manifest)
    return Counter(total=len(files),unused=len(extra),bytes=size,volumes=1)

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('root',type=Path)
    parser.add_argument('--archive',type=Path)
    args=parser.parse_args()
    stats=Counter()
    for d in sorted(args.root.glob('GTM*')) if not (args.root/'main.tex').exists() else [args.root]:
        if (d/'main.tex').exists():
            c=clean(d,args.archive)
            stats.update(c)
            if c['unused'] or d.name=='GTM211':print(d.name,dict(c))
    print('TOTAL',dict(stats))
