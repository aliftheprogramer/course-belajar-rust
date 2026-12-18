#!/usr/bin/env python3
"""Ubah tag <Listing> (Rust Book) menjadi <figure class="listing"> -> folder src-build/."""
import re, os, shutil, glob, html
SRC, OUT = 'src', 'src-build'
shutil.rmtree(OUT, ignore_errors=True); os.makedirs(OUT)

def inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r'`([^`]+)`', r'<code>\1</code>', t)
    return re.sub(r'(?<![\w*])\*([^*]+)\*(?![\w*])', r'<em>\1</em>', t)

def attrs(s):
    return dict(re.findall(r'([\w-]+)="(.*?)"(?=\s+[\w-]+=|\s*$)', s))

def conv(text):
    out = []
    for line in text.split('\n'):
        m = re.match(r'^<Listing\b(.*)>\s*$', line)
        if m:
            a = attrs(m.group(1).strip())
            idattr = f' id="listing-{a["number"]}"' if 'number' in a else ''
            out.append(f'<figure class="listing"{idattr}>')
            if 'file-name' in a:
                out.append(f'<span class="file-name">Nama file: {html.escape(a["file-name"])}</span>')
            out.append('')
            pending = a
            out.append('\x00CAP' + repr(a))
            continue
        if line.strip() == '</Listing>':
            # cari penanda terakhir
            for i in range(len(out) - 1, -1, -1):
                if out[i].startswith('\x00CAP'):
                    a = eval(out[i][4:]); del out[i]; break
            out.append('')
            if 'caption' in a:
                n = f'Kode {a["number"]}: ' if 'number' in a else ''
                out.append(f'<figcaption>{n}{inline(a["caption"])}</figcaption>')
            out.append('</figure>')
            continue
        out.append(line)
    return '\n'.join(out)

for p in glob.glob(f'{SRC}/*.md'):
    t = open(p, encoding='utf8').read()
    open(os.path.join(OUT, os.path.basename(p)), 'w', encoding='utf8').write(conv(t))
shutil.copytree(f'{SRC}/img', f'{OUT}/img')
print('ok', len(glob.glob(f'{OUT}/*.md')), 'file')
