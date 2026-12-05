#!/usr/bin/env python3
"""Apply reviewed cue-level corrections to original SRT files.

Reads corrections/*.txt. Each file has @source, @sha1 (git blob hash of the
untouched original), @cues (expected cue count), @output, then rows:
    SPAN|ANCHOR|NEW TEXT
ANCHOR is a phrase from the first original cue to replace (searched forward, so
numbering mistakes cannot silently hit the wrong cue). NEW TEXT replaces SPAN
consecutive cues; use ' // ' between cue texts for explicit splits, otherwise
words are spread in proportion to the original cue lengths. Original cue
numbers, timestamps and source files are never changed.
"""
import hashlib, re, sys, textwrap
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TS = re.compile(r'^(\d{2}):(\d{2}):(\d{2}),(\d{3}) --> (\d{2}):(\d{2}):(\d{2}),(\d{3})$')
WIDTH = 42

def blob_sha(raw):
    return hashlib.sha1(b'blob %d\0' % len(raw) + raw).hexdigest()

def parse(raw):
    text = raw.decode('utf-8-sig').replace('\r\n', '\n').strip()
    return [b.split('\n') for b in re.split(r'\n\s*\n', text)]

def norm(s):
    return re.sub(r'\s+', ' ', s.replace('\u2019', "'")).strip().lower()

def ms(a):
    h, m, s, f = map(int, a)
    return ((h * 60 + m) * 60 + s) * 1000 + f

def spread(words, lengths):
    out, p, total = [], 0, 0
    for j, w in enumerate(lengths):
        total += w
        q = max(p + 1, min(round(len(words) * total / sum(lengths)), len(words) - (len(lengths) - j - 1)))
        out.append(' '.join(words[p:q]))
        p = q
    return out

def run(patch):
    meta, rows = {}, []
    for line in patch.read_text(encoding='utf-8').splitlines():
        if not line.strip() or line.startswith('#'):
            continue
        if line.startswith('@'):
            k, v = line[1:].split('=', 1)
            meta[k.strip()] = v.strip()
        else:
            n, anchor, text = line.split('|', 2)
            rows.append((int(n), norm(anchor), text.strip()))
    raw = (ROOT / meta['source']).read_bytes()
    assert blob_sha(raw) == meta['sha1'], patch.name + ': source file changed'
    cues = parse(raw)
    original = [list(c) for c in cues]
    assert len(cues) == int(meta['cues']), patch.name + ': cue count differs'
    pos = 0
    for n, anchor, text in rows:
        i = next((k for k in range(pos, len(cues)) if anchor in norm(' '.join(cues[k][2:]))), None)
        assert i is not None and i + n <= len(cues), '%s: anchor not found after cue %d: %s' % (patch.name, pos, anchor)
        parts = [p.strip() for p in text.split(' // ')]
        if len(parts) == 1 and n > 1:
            parts = spread(text.split(), [max(1, len(' '.join(c[2:]))) for c in cues[i:i + n]])
        assert len(parts) == n, '%s: cue %s needs %d parts' % (patch.name, cues[i][0], n)
        for k, p in enumerate(parts):
            cues[i + k][2:] = textwrap.wrap(p, WIDTH, break_long_words=False, break_on_hyphens=False)
        pos = i + n
    long_lines = fast = 0
    for i, c in enumerate(cues, 1):
        assert c[0] == str(i) == original[i - 1][0] and c[1] == original[i - 1][1], 'numbering or timing changed'
        m = TS.match(c[1])
        assert m and ms(m.groups()[4:]) > ms(m.groups()[:4]), 'bad timestamp in cue %d' % i
        body = ' '.join(c[2:])
        assert body.strip(), 'empty cue %d' % i
        dur = (ms(m.groups()[4:]) - ms(m.groups()[:4])) / 1000
        long_lines += len(c) - 2 > 2
        fast += len(body) / max(dur, 0.1) > 21
    out = ROOT / meta['output']
    out.parent.mkdir(exist_ok=True)
    out.write_text('\n\n'.join('\n'.join(c) for c in cues) + '\n', encoding='utf-8-sig')
    print('%s: %d cues, %d rows applied, %d cues over two lines, %d cues over 21 cps' % (meta['output'], len(cues), len(rows), long_lines, fast))

if __name__ == '__main__':
    files = sorted((ROOT / 'corrections').glob('*.txt'))
    if not files:
        sys.exit('no correction files')
    for f in files:
        run(f)
