# Run from any directory before publishing a new release.
import pathlib, re, json, hashlib
root=pathlib.Path(__file__).resolve().parents[1]
f=root/'sw.js'; s=f.read_text(encoding='utf-8')
m=re.search(r'const HASHES=(\{[^\n]*\});',s)
hashes=json.loads(m.group(1))
for name in hashes:
    hashes[name]=hashlib.sha256((root/('index.html' if name=='./' else name)).read_bytes()).hexdigest()
f.write_text(s[:m.start(1)]+json.dumps(hashes,separators=(',',':'))+s[m.end(1):],encoding='utf-8')
