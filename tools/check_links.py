"""Check every link, section anchor and image in docs/.   python tools/check_links.py"""
import glob, os, re, sys
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'docs')
def anchors(t):
    out, seen = set(), {}
    for m in re.finditer(r'^#+\s+(.*)$', t, re.M):
        h = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', m.group(1)).replace('`', '').replace('*', '').strip().lower()
        a = re.sub(r'[^\w\- ]', '', h).replace(' ', '-')
        n = seen.get(a, 0); seen[a] = n + 1
        out.add(a if n == 0 else f'{a}-{n}')
    return out
pages = {os.path.basename(p): open(p, encoding='utf-8').read() for p in glob.glob(os.path.join(D, '*.md'))}
A = {k: anchors(v) for k, v in pages.items()}
bad, total = [], 0
for k, v in pages.items():
    for m in re.finditer(r'\]\(([^)\s]+)\)', v):
        t = m.group(1)
        if re.match(r'https?:|mailto:', t): continue
        total += 1
        f, _, a = t.partition('#')
        if f.startswith('img/'):
            if not os.path.exists(os.path.join(D, f)): bad.append((k, t))
        elif f and f not in pages: bad.append((k, t))
        elif a and a not in A[f or k]: bad.append((k, t))
print(f'{len(pages)} pages, {total} links, {len(bad)} broken')
for b in bad[:50]: print('  ', *b)
sys.exit(1 if bad else 0)
