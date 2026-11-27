#!/usr/bin/env python3
"""Re-inject the shared header, footer and overlays into every page.

Edit tools/partials/header.html, footer.html or overlays.html, then run:
    python3 tools/sync_partials.py
{{ROOT}} is replaced with the right relative path for each page, and the current page's
menu link gets aria-current="page". Standard library only. The site works without ever running this.
"""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.dirname(HERE)
SKIP = {'tools', 'content_export', 'docs', 'assets', 'data', 'dist', '.git'}
NAMES = ('header', 'footer', 'overlays')

def load(name):
    with open(os.path.join(HERE, 'partials', name + '.html'), encoding='utf-8') as f:
        return f.read().strip()

def main():
    parts = {n: load(n) for n in NAMES}
    changed = 0
    for dirpath, dirnames, filenames in os.walk(SITE):
        dirnames[:] = [d for d in dirnames if d not in SKIP]
        for fn in filenames:
            if not fn.endswith('.html') or fn == 'tests.html':
                continue
            path = os.path.join(dirpath, fn)
            rel = os.path.relpath(path, SITE).replace(os.sep, '/')
            root = '/' if fn == '404.html' else '../' * rel.count('/')
            with open(path, encoding='utf-8') as f:
                html = f.read()
            new = html
            for n in NAMES:
                block = parts[n].replace('{{ROOT}}', root)
                if n == 'header' and fn != '404.html':
                    target = 'href="%s%s"' % (root, rel)
                    block = block.replace(target, target + ' aria-current="page"')
                new = re.sub(r'<!-- partial:%s -->.*?<!-- /partial:%s -->' % (n, n), lambda m: block, new, flags=re.S)
            if new != html:
                with open(path, 'w', encoding='utf-8') as f:
                    f.write(new)
                changed += 1
    print('Updated %d page(s).' % changed)

if __name__ == '__main__':
    sys.exit(main())
