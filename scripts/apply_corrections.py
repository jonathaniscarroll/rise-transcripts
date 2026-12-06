#!/usr/bin/env python3
"""Apply reviewed cue-level corrections to original SRT files.

Reads corrections/*.txt. Each file has @source, @sha1 (git blob hash of the
untouched original), @cues (expected cue count), @output, then rows in file order:
  SPAN|ANCHOR|NEW TEXT   replaces SPAN consecutive cues starting at the first cue
                         containing ANCHOR. Use ' // ' between cue texts for an
                         explicit split; otherwise words are spread by cue length.
                         The whole cue text is replaced, so retype every word that
                         should remain (a warning lists original words not kept).
  ~|OLD => NEW           replaces OLD with NEW inside the first cue (at or after the
                         previous row) whose text contains OLD. Words not mentioned
                         are left exactly as they were. OLD must lie inside one cue.
Matching ignores case for ANCHOR, treats curly and straight apostrophes alike and
collapses line breaks. Original cue numbers, timestamps and source files are never
changed. Rows are applied forward through the file, so numbering mistakes cannot
silently hit an earlier cue.
"""
import hashlib, re, sys, textwrap
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TS = re.compile(r'^(\d{2}):(\d{2}):(\d{2}),(\d{3}) --> (\d{2}):(\d{2}):(\d{2}),(\d{3})$')
WIDTH = 42
QUOTE = chr(39)
CURLY = chr(0x2019)

def blob_sha(raw):
    return hashlib.sha1(b'blob %d\0' % len(raw) + raw).hexdigest()

def parse(raw):
    text = raw.decode('utf-8-sig').replace('\r\n', '\n').strip()
    return [b.split('\n') for b in re.split(r'\n\s*\n', text)]

def flat(c):
    return re.sub(r'\s+', ' ', ' '.join(c[2:])).strip()

def straight(s):
    return s.replace(CURLY, QUOTE)

def norm(s):
    return re.sub(r'\s+', ' ', straight(s)).strip().lower()

def words(s):
    return re.findall(r'[\w\x27]+', straight(s).lower())

def ms(a):
    h, m, s, f = map(int, a)
    return ((h * 60 + m) * 60 + s) * 1000 + f

def spread(ws, lengths):
    out, p, total = [], 0, 0
    for j, w in enumerate(lengths):
        total += w
        q = max(p + 1, min(round(len(ws) * total / sum(lengths)), len(ws) - (len(lengths) - j - 1)))
        out.append(' '.join(ws[p:q]))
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
        elif line.startswith('~|'):
            old, new = line[2:].split(' => ', 1)
            rows.append(('sub', old.strip(), new.strip()))
        else:
            n, anchor, text = line.split('|', 2)
            rows.append((int(n), norm(anchor), text.strip()))
    raw = (ROOT / meta['source']).read_bytes()
    assert blob_sha(raw) == meta['sha1'], patch.name + ': source file changed'
    cues = parse(raw)
    original = [list(c) for c in cues]
    assert len(cues) == int(meta['cues']), patch.name + ': cue count differs'
    pos, warnings = 0, []
    for kind, a, b in rows:
        if kind == 'sub':
            old = straight(a)
            hit = next(((k, straight(flat(cues[k])).find(old)) for k in range(pos, len(cues))
                        if old in straight(flat(cues[k]))), None)
            assert hit, '%s: text not found after cue %d: %s' % (patch.name, pos + 1, a)
            i, at = hit
            t = flat(cues[i])
            cues[i][2:] = textwrap.wrap(t[:at] + b + t[at + len(old):], WIDTH, break_long_words=False, break_on_hyphens=False)
            pos = i
            continue
        n, anchor, text = kind, a, b
        i = next((k for k in range(pos, len(cues)) if anchor in norm(flat(cues[k]))), None)
        assert i is not None and i + n <= len(cues), '%s: anchor not found after cue %d: %s' % (patch.name, pos + 1, anchor)
        parts = [p.strip() for p in text.split(' // ')]
        if len(parts) == 1 and n > 1:
            parts = spread(text.split(), [max(1, len(flat(c))) for c in cues[i:i + n]])
        assert len(parts) == n, '%s: cue %s needs %d parts' % (patch.name, cues[i][0], n)
        old_words = words(' '.join(flat(c) for c in cues[i:i + n]))
        lost = [w for w in old_words if w not in set(words(text))]
        if len(lost) > 0.4 * max(len(old_words), 1):
            warnings.append('cue %s: %d of %d original words not kept' % (cues[i][0], len(lost), len(old_words)))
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
    for w in warnings:
        print('  WARNING', w)

if __name__ == '__main__':
    files = sorted((ROOT / 'corrections').glob('*.txt'))
    if not files:
        sys.exit('no correction files')
    for f in files:
        run(f)
