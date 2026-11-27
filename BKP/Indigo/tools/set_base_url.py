#!/usr/bin/env python3
"""Switch the public base URL used in canonical links, Open Graph tags, JSON-LD, sitemap.xml and robots.txt.

    python3 tools/set_base_url.py https://www.indigoluxuryresidence.com

Standard library only.
"""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.dirname(HERE)
SKIP = {'tools', 'content_export', 'assets', '.git', 'dist'}

def current_base():
    with open(os.path.join(SITE, 'index.html'), encoding='utf-8') as f:
        m = re.search(r'<link rel="canonical" href="([^"]+?)/"', f.read())
    return m.group(1) if m else None

def main():
    if len(sys.argv) != 2 or not sys.argv[1].startswith('http'):
        print(__doc__); return 1
    new = sys.argv[1].rstrip('/')
    old = current_base()
    if not old:
        print('Could not find the current base URL in index.html'); return 1
    n = 0
    for dirpath, dirnames, filenames in os.walk(SITE):
        dirnames[:] = [d for d in dirnames if d not in SKIP]
        for fn in filenames:
            if fn.endswith(('.html', '.xml', '.txt')) or fn in ('_redirects',):
                p = os.path.join(dirpath, fn)
                with open(p, encoding='utf-8') as f:
                    s = f.read()
                if old in s:
                    with open(p, 'w', encoding='utf-8') as f:
                        f.write(s.replace(old, new))
                    n += 1
    print('Replaced %s with %s in %d file(s).' % (old, new, n))

if __name__ == '__main__':
    sys.exit(main())
