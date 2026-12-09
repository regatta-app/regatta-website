#!/usr/bin/env python3
"""Brand check for the website: new lines in site/ stay inside the brand guide (BRAND.md, v2.2, Daniela, 8 Dec 2026).

Purpose: BRAND.md section 12 (website rules; app rules 1, 2, 5, 6, 7, 9, 10, 11 apply too) and section 15. This check
reads only the lines a branch ADDS to the site's pages, styles and scripts, compared with a base ref, and on each added
line only the values that are NEW: a value that the removed lines of the same hunk already had is not a finding. So the
Legacy values that are there today never fail it: an edit that touches a line with a Legacy value, or that removes or
merges a Legacy name (--light-90, --deep-12), passes; a Legacy value typed in a new place still fails. Clean-ups of Legacy values are their own proposal (BRAND.md section 16). It lives in
tools/, outside site/, so it is never published.
Inputs: `git diff -U0 <merge-base of base and HEAD>` of site/**/*.html, *.css, *.js (the working tree, so uncommitted
lines count too), or a unified diff given with --diff. Read as text; nothing is built or run.
Outputs: one line per finding (file:line, what, the value, the allowed value) and exit 1; or an ok line and exit 0.
With no changed line in site/ it prints ok and exits 0. A base ref that cannot be found is an error: exit 2.
--all counts the off-guide values in the whole site today, as a report only, and always exits 0.
Callers: the workflow "Brand check" (.github/workflows/brand-check.yml) on every PR, with --base origin/<PR base>;
by hand before a PR that touches site/ (put its result in the PR body).

What is flagged on an added line:
  1. a font size not on the website scale (px; phones 24, 32, 40 too), a decimal px size, a rem, vw or clamp() size,
     and a --fs-* size variable set off the scale;
  2. a font family other than Tenor Sans, Inter or Playfair Display SC first in the list (system fallbacks after it are
     fine); Cormorant SC is flagged;
  3. a font weight other than 400 or 600 (500, 700 and bold are retired);
  4. a hex, rgb() or rgba() colour not in ALLOWED_COLOURS (a retired one names its replacement where the guide gives one);
  5. a section title not at 44 (32 on phones): an <h2 with an inline px size, an h2 CSS rule with a px size on the same
     line, or the --fs-title variable; on the privacy page (site/privacy/) an h2 at 28 or 24 passes too (N11);
  6. a corner radius not in RADII;
  7. orange (#F05910, rgba(240,89,16,..), the retired #FF5A1F) on a line that also has :hover, :focus, :active, a border
     or an outline;
  8. an outside font link (Google Fonts and the like): fonts are self-hosted;
  9. a letter-spacing other than .06em, .1em or .14em (0 and normal pass);
 10. a 2px or 4px border width (lines are 1px, bars 3px).
A new inline style attribute is printed as a note and does not fail the check: the app's no-inline-style rule (section 11
rule 3) is not among the app rules that section 12 rule 1 applies to the website.
Not covered (check by eye, BRAND.md section 15): logo, icons, copy style, standard components, spacing, shadows, layers,
breakpoints, tap targets, line heights, images, colours typed by hand instead of variables, outline and focus-ring widths,
orange bars or icons when the state, border or outline is on another line. Its limits, said plainly: it reads line by
line, so a rule split over lines is judged by the line the value is on; a moved line counts as added only for the values
its hunk did not already have (a value is matched by kind and value, counted: a hunk that removes one and adds two
has one new; within a hunk it is not matched by property or selector); a unitless size
(an SVG attribute font-size="7") is not read. It never changes a file.

Run from the repository root:  python3 tools/check_brand.py                    (added lines vs origin/main)
                               python3 tools/check_brand.py --base <ref>
                               python3 tools/check_brand.py --all              (report of the whole site, exit 0)
                               python3 tools/check_brand.py --diff <file|->    (read a unified diff instead of git)
"""
import argparse, re, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# ---------------------------------------------------------------- VALUES
# Values come from BRAND.md v2.2. Only the owner changes them.
# (The owner is Daniela Morales. A session that finds a value wrong proposes it as BRAND.md section 14 says.)
SIZES_PX = sorted([13, 15, 17, 20, 28, 44, 64, 83] + [24, 32, 40])  # section 3: website 8 steps + phone sizes
SECTION_TITLE_PX = [44, 32]                                       # section 12 rule 4: 44, 32 on phones
PRIVACY_HEADING_PX = [28, 24]                                     # section 12 rule 4, exception N11: privacy page h2
PRIVACY_PAGES = 'site/privacy/'
WEIGHTS = [400, 600]                                              # section 3 (T6); 'normal' is 400; 500 and 700 retired
FAMILIES = ['tenor sans', 'inter', 'playfair display sc']         # section 2, website column
FONT_VARS = ['--rg-fh', '--rg-fb', '--rg-fm']                     # the app-demo widgets' own font variables
FAMILY_HINTS = {'cormorant sc': "'Playfair Display SC' (the wordmark, BRAND.md section 2)"}
FALLBACKS = ['serif', 'sans-serif', 'monospace', 'system-ui', '-apple-system', 'blinkmacsystemfont', 'segoe ui',
             'georgia', 'times new roman', 'helvetica neue', 'helvetica', 'arial', 'playfair display', 'inherit']
RADII = ['10px', '7px', '4px', '999px', '50%', '0']               # section 5 (D6c, F3, F6a)
LETTER_SPACING_EM = [0.06, 0.1, 0.14]                             # section 3 (T4, T5, T8)
LINE_WIDTHS_FLAGGED_PX = [2, 4]                                   # section 5 (C2, F2, F6e): 1px lines, 3px bars
ALLOWED_COLOURS = (
    ['#0D3769', '#F5EEE3', '#CAA229', '#F05910']                  # 4.1 brand: navy, cream, gold, orange
    + ['#071833', '#F3F6FB', '#4E5A6B', '#C3CFDF', '#8397B3']     # 4.3 website: deep navy, light text, grey, line, muted
    + ['rgba(7,24,51,.82)', 'rgba(7,24,51,.55)', 'rgba(7,24,51,.45)', 'rgba(7,24,51,.4)', 'rgba(7,24,51,.24)',
       'rgba(7,24,51,.2)', 'rgba(7,24,51,.1)', 'rgba(7,24,51,.03)', 'rgba(7,24,51,0)']  # 4.3 website tints (X1; N8): --deep-82 ... --deep-0
    + ['rgba(243,246,251,.45)', 'rgba(243,246,251,.4)']           # 4.3 website tints: --light-45, --light-40
    + ['rgba(13,55,105,.12)', 'rgba(13,55,105,.35)']              # 4.3 website tints: --navy-12, --navy-35
)                                                                 # Legacy, not allowed: --deep-12 (.12), --light-90 (.9)
RETIRED_COLOURS = {                                               # 4.5 in full; the replacement where the guide gives one
    '#FF5A1F': '#F05910 (Orange)',
    '#7E8DA6': '#8397B3 (Muted)',
    '#3A5BB0': 'none named: a colour from BRAND.md 4.1 or 4.3',
    '#9A5B00': '--warn #A93C0A (4.2, app only; not a website colour)',
    '#E0B84A': 'gold #CAA229 (4.2, dark --warn)',
    '#45B876': 'one green #2E8B57 (4.4; not a website colour)',
    '#2E9E62': '#2E8B57 (4.4; not a website colour)',
    '#D9802A': "the mark's own sails #CAA229 / #F05910 / #0D3769 (section 1)",
    '#F3A95D': "the mark's own sails #CAA229 / #F05910 / #0D3769 (section 1)",
    '#F47A3D': 'gold #CAA229 (4.2, dark --sig-deep)',
    '#C55A11': 'none named: a colour from BRAND.md 4.1 or 4.3',
}
OPEN_COLOURS = {}
FONT_LINK_HOSTS = ['fonts.googleapis', 'fonts.gstatic', 'use.typekit', 'fonts.bunny', 'fonts.adobe']
NOTE_ONLY = {'new inline style'}                                  # printed, never fails (see above)
# ---------------------------------------------------------------- end of VALUES

HEX = re.compile(r'#(?:[0-9a-fA-F]{8}|[0-9a-fA-F]{6}|[0-9a-fA-F]{3,4})\b')
RGB = re.compile(r'rgba?\(\s*(\d{1,3})\s*,\s*(\d{1,3})\s*,\s*(\d{1,3})\s*(?:[,/]\s*([\d.]+%?)\s*)?\)', re.I)
SIZE = re.compile(r'(?:font-size|fontSize)\s*[:=]\s*[\'"`]?([^;}"\'`\n]+)', re.I)
SHORTHAND = re.compile(r'(?<![\w-])font\s*:\s*([^;}"\'`\n]+)', re.I)
FAMILY = re.compile(r'(?:font-family|fontFamily)\s*[:=]\s*([^;}`\n]+)', re.I)
WEIGHT = re.compile(r'(?:font-weight|fontWeight)\s*[:=]\s*[\'"`]?([\w.-]+)', re.I)
RADIUS = re.compile(r'(?:border-radius|borderRadius|border-(?:top|bottom)-(?:left|right)-radius)\s*[:=]\s*[\'"`]?([^;}"\'`\n]+)', re.I)
SPACING = re.compile(r'(?:letter-spacing|letterSpacing)\s*[:=]\s*[\'"`]?([^;}"\'`\n]+)', re.I)
BORDER = re.compile(r'(?<![\w-])border(?:-(?:top|right|bottom|left|block|inline)(?:-(?:start|end))?)?(?:-width)?\s*:\s*([^;}"\'`\n]+)', re.I)
FS_VAR = re.compile(r'(--fs-[\w-]+)\s*:\s*([^;}"\'`\n]+)')
H2_RULE = re.compile(r'(?:^|[\s,}>])h2\b[^{};]*\{[^}]*?font-size\s*:\s*(\d+(?:\.\d+)?)px', re.I)
INLINE = re.compile(r'\bstyle\s*=\s*\\?["\']')
STATE = re.compile(r':hover|:focus|:active|\bborder(?![\w-]*(?:radius|spacing|collapse))|\boutline', re.I)
H2 = re.compile(r'<h2\b[^>]*>', re.I)
VAR = re.compile(r'var\([^()]*(?:\([^()]*\)[^()]*)*\)')
QUOTES = '\'"`'


def rgba_key(r, g, b, a=1.0):
    return (int(r), int(g), int(b), round(float(a), 2))


def colour_key(text):
    """(r, g, b, alpha) of a colour literal, None when it does not parse."""
    if text.startswith('#'):
        h = text[1:]
        if len(h) in (3, 4):
            h = ''.join(c * 2 for c in h)
        a = int(h[6:8], 16) / 255 if len(h) == 8 else 1.0
        return rgba_key(int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), a)
    m = RGB.fullmatch(text.strip())
    if not m:
        return None
    a = m.group(4)
    a = 1.0 if a is None else (float(a[:-1]) / 100 if a.endswith('%') else float(a))
    return rgba_key(m.group(1), m.group(2), m.group(3), a)


ALLOWED = {colour_key(c): c for c in ALLOWED_COLOURS}
RETIRED = {colour_key(c): (c, v) for c, v in RETIRED_COLOURS.items()}
OPEN = {colour_key(c): (c, v) for c, v in OPEN_COLOURS.items()}


def nearest_colour(key):
    return min(ALLOWED, key=lambda k: sum((x - y) ** 2 for x, y in zip(k[:3], key[:3])) + (255 * (k[3] - key[3])) ** 2)


def is_orange(text):
    k = colour_key(text)
    return bool(k) and (k[:3] in ((240, 89, 16), (255, 90, 31)))


def nearest(n, steps):
    return min(steps, key=lambda s: (abs(s - n), s))


def size_findings(value):
    """[(what, value, nearest)] for one font-size value."""
    v = re.sub(r'\s*!important\s*$', '', VAR.sub(' ', value).strip())
    out = []
    if re.search(r'clamp\(|\d(?:\.\d+)?rem\b|\d(?:\.\d+)?v[wh]\b', v):
        out.append(('font size not in px', v, 'a px step: %s' % ', '.join(map(str, SIZES_PX))))
        return out
    for m in re.finditer(r'(?<![\w.])(\d+(?:\.\d+)?)px\b', v):
        n = float(m.group(1))
        if n != int(n):
            out.append(('decimal font size', m.group(0), '%dpx' % nearest(n, SIZES_PX)))
        elif int(n) not in SIZES_PX:
            out.append(('font size off the scale', m.group(0), '%dpx' % nearest(n, SIZES_PX)))
    return out


def family_findings(value):
    value = re.split(r'"\s*(?:/?>|[\w-]+=)', value)[0]                # the end of an HTML style attribute
    v = re.sub(r'!important', '', value).strip().strip(QUOTES + ',').strip()
    if re.fullmatch(r'(?:inherit|initial|unset)', v, re.I):
        return []
    if re.fullmatch(r'var\(\s*(?:%s)\b[^)]*\)' % '|'.join(map(re.escape, FONT_VARS)), v):
        return []
    names = [n.strip().strip(QUOTES + '\\ ').lower() for n in VAR.sub('', v).split(',') if n.strip()]
    if not names:
        return []
    first, rest = names[0], names[1:]
    out = []
    if first not in FAMILIES:
        out.append(('font family not in the guide', v[:60],
                    FAMILY_HINTS.get(first, "'Tenor Sans' | 'Inter' | 'Playfair Display SC'")))
    bad = [n for n in rest if n not in FALLBACKS + FAMILIES]
    if bad and not out:
        out.append(('font family not in the guide', ', '.join(bad)[:60], 'system fallbacks only after the brand face'))
    return out


def weight_findings(value):
    v = value.strip().lower()
    if v in ('inherit', 'initial', 'unset', 'normal') or v.startswith('var'):
        return []
    n = {'bold': 700, 'bolder': 700, 'lighter': 300}.get(v)
    if n is None:
        try:
            n = int(float(v))
        except ValueError:
            return []
    return [] if n in WEIGHTS else [('font weight not 400 or 600', value.strip(), str(nearest(n, WEIGHTS)))]


def shorthand_findings(value):
    """font: [style] [weight] size[/line-height] family"""
    v = VAR.sub(' VAR ', value)
    out = []
    m = re.search(r'(?<![\w.#-])(\d+(?:\.\d+)?(?:px|rem)|clamp\([^)]*\))(?:\s*/\s*[\w.]+)?', v)
    if not m:
        return []
    out += size_findings(m.group(1))
    for w in v[:m.start()].split():
        if re.fullmatch(r'\d{3}|bold|bolder|lighter', w, re.I):
            out += weight_findings(w)
    fam = value[value.find(m.group(1)) + len(m.group(1)):] if m.group(1) in value else ''
    fam = re.sub(r'^\s*/\s*[\w.]+', '', fam).strip()
    if fam:
        out += family_findings(fam)
    return out


def radius_findings(value):
    v = VAR.sub(' ', value).replace('!important', '').strip()
    out = []
    for part in v.split():
        if part not in RADII and not re.fullmatch(r'0(?:px)?|inherit|initial', part):
            n = re.fullmatch(r'(\d+(?:\.\d+)?)px', part)
            near = nearest(float(n.group(1)), [10, 7, 4, 999]) if n else None
            out.append(('corner radius off the guide', part, '%spx' % near if near is not None else ' | '.join(RADII)))
    return out


def spacing_findings(value):
    v = VAR.sub(' ', value).replace('!important', '').strip().lower()
    if not v or v in ('normal', 'inherit', 'initial', 'unset') or re.fullmatch(r'0(?:px|em)?', v):
        return []
    m = re.fullmatch(r'(-?\d*\.?\d+)em', v)
    if m and round(float(m.group(1)), 3) in LETTER_SPACING_EM:
        return []
    return [('letter-spacing off the guide', v[:30], ' | '.join(('%g' % e).lstrip('0') + 'em' for e in LETTER_SPACING_EM))]


def border_findings(value):
    v = VAR.sub(' ', value).replace('!important', '')
    return [('line width off the guide', m.group(0), '1px for lines, 3px for bars')
            for m in re.finditer(r'(?<![\w.-])(\d+)px\b', v) if int(m.group(1)) in LINE_WIDTHS_FLAGGED_PX]


def fs_var_findings(name, value):
    out = [(what + ' (%s)' % name, val, near) for what, val, near in size_findings(value)]
    if name == '--fs-title':
        for m in re.finditer(r'(?<![\w.])(\d+(?:\.\d+)?)px\b', value):
            if float(m.group(1)) not in SECTION_TITLE_PX:
                out.append(('section title not 44', m.group(0), '44px (32px on phones)'))
    return out


def colour_findings(line):
    out = []
    for m in list(HEX.finditer(line)) + list(RGB.finditer(line)):
        text = m.group(0)
        if text.startswith('#') and len(text) == 4 and not re.search(r'(?:color|background|fill|stroke|border|outline|shadow)[^;]*$', line[:m.start()], re.I):
            continue                                              # a short #abc outside a colour property is an id or anchor
        k = colour_key(text)
        if k is None or k in ALLOWED:
            continue
        if k in RETIRED:
            out.append(('retired colour', text, RETIRED[k][1]))
        elif k in OPEN:
            out.append(('colour not decided', text, OPEN[k][1]))
        else:
            out.append(('colour not in the guide', text, ALLOWED[nearest_colour(k)]))
    return out


def line_findings(line, rel=''):
    """Every finding on one line of HTML, CSS or JS (of file rel): [(what, value, nearest allowed)]."""
    titles = SECTION_TITLE_PX + (PRIVACY_HEADING_PX if rel.startswith(PRIVACY_PAGES) else [])
    out = []
    for m in SIZE.finditer(line):
        out += size_findings(m.group(1))
    for m in SHORTHAND.finditer(line):
        out += shorthand_findings(m.group(1))
    for m in FAMILY.finditer(line):
        out += family_findings(m.group(1))
    for m in WEIGHT.finditer(line):
        out += weight_findings(m.group(1))
    for m in RADIUS.finditer(line):
        out += radius_findings(m.group(1))
    for m in SPACING.finditer(line):
        out += spacing_findings(m.group(1))
    for m in BORDER.finditer(line):
        out += border_findings(m.group(1))
    for m in FS_VAR.finditer(line):
        out += fs_var_findings(m.group(1), m.group(2))
    out += colour_findings(line)
    for m in H2.finditer(line):
        for s in re.finditer(r'font-size\s*:\s*(\d+(?:\.\d+)?)px', m.group(0)):
            if float(s.group(1)) not in titles:
                out.append(('section title not 44', s.group(1) + 'px', '44px (32px on phones, in the stylesheet)'))
    for m in H2_RULE.finditer(line):
        if float(m.group(1)) not in titles:
            out.append(('section title not 44', m.group(1) + 'px', '44px (32px on phones)'))
    for _ in INLINE.finditer(line):
        out.append(('new inline style', 'style="..."', 'a class in the shared stylesheet (BRAND.md section 12 rule 3)'))
    if STATE.search(line) and any(is_orange(m.group(0)) for m in list(HEX.finditer(line)) + list(RGB.finditer(line))):
        out.append(('orange on hover, focus, click or a line', STATE.search(line).group(0),
                    'navy, gold or opacity: orange is for the logo and one chart highlight (BRAND.md 4.1)'))
    low = line.lower()
    for host in FONT_LINK_HOSTS:
        if host in low:
            out.append(('outside font link', host, 'self-hosted fonts (site/assets/fonts)'))
    return out


# ---------------------------------------------------------------- which files, which lines
def checked(rel):
    return rel.startswith('site/') and rel.endswith(('.html', '.css', '.js'))


def front_end_files():
    return sorted(p.relative_to(ROOT).as_posix() for p in (ROOT / 'site').rglob('*')
                  if p.is_file() and p.suffix in ('.html', '.css', '.js'))


def file_lines(rel):
    try:
        return (ROOT / rel).read_text(encoding='utf-8', errors='replace').split('\n')
    except OSError:
        return []


def hunks(diff_text):
    """[(file, [removed text], [(line number, added text)])] for every hunk of a unified diff (-U0).
    The hunk header's counts say where a hunk ends, so a '--- '/'+++ ' line inside a hunk is a line, not a header."""
    out, rel, n, old_left, new_left = [], None, 0, 0, 0
    for ln in diff_text.split('\n'):
        if old_left > 0 or new_left > 0:
            if ln.startswith('-'):
                out[-1][1].append(ln[1:])
                old_left -= 1
            elif ln.startswith('+'):
                out[-1][2].append((n, ln[1:]))
                n, new_left = n + 1, new_left - 1
            elif ln.startswith(' '):
                n, old_left, new_left = n + 1, old_left - 1, new_left - 1
            continue                                              # '\ No newline at end of file' and the like
        if ln.startswith('+++ '):
            p = ln[4:].strip()
            rel = None if p == '/dev/null' else (p[2:] if p.startswith(('a/', 'b/')) else p).strip('"')
        elif ln.startswith('@@'):
            m = re.match(r'@@ -\d+(?:,(\d+))? \+(\d+)(?:,(\d+))? @@', ln)
            if m and rel is not None:
                old_left, n, new_left = int(m.group(1) or 1), int(m.group(2)), int(m.group(3) or 1)
                out.append((rel, [], []))
    return out


def added_lines(diff_text):
    """[(file, line number, text)] for every added line of a unified diff with -U0."""
    return [(rel, n, text) for rel, _, added in hunks(diff_text) for n, text in added]


def git_diff(base):
    def git(*args):
        return subprocess.run(['git', '-C', str(ROOT)] + list(args), capture_output=True, text=True)
    if git('rev-parse', '--verify', '-q', base + '^{commit}').returncode != 0:
        return None
    mb = git('merge-base', base, 'HEAD')
    ref = mb.stdout.strip() if mb.returncode == 0 and mb.stdout.strip() else base
    d = git('-c', 'core.quotePath=false', 'diff', '-U0', '--no-color', '--no-ext-diff', ref, '--',
            ':(glob)site/**/*.html', ':(glob)site/**/*.css', ':(glob)site/**/*.js')
    return d.stdout if d.returncode == 0 else None


def finding_key(what, value):
    """What a finding is matched on between removed and added lines: its kind and its value (a colour by its rgba)."""
    k = colour_key(value) if what in ('colour not in the guide', 'retired colour', 'colour not decided') else None
    return (what, k if k is not None else re.sub(r'\s+', '', value).lower())


def findings_for(hunk_list):
    """Findings on the added lines, less the ones the removed lines of the same hunk already had (counted)."""
    out = []
    for rel, removed, added in hunk_list:
        if not checked(rel):
            continue
        had = {}
        for text in removed:
            for what, value, _ in line_findings(text, rel):
                k = finding_key(what, value)
                had[k] = had.get(k, 0) + 1
        for n, text in added:
            for what, value, near in line_findings(text, rel):
                k = finding_key(what, value)
                if had.get(k, 0) > 0:
                    had[k] -= 1                                   # the hunk had it before: not new
                else:
                    out.append((rel, n, what, value, near))
    return out


def report_all():
    totals, per_file = {}, []
    for rel in front_end_files():
        counts = {}
        for ln in file_lines(rel):
            for what, _, _ in line_findings(ln, rel):
                counts[what] = counts.get(what, 0) + 1
                totals[what] = totals.get(what, 0) + 1
        per_file.append((rel, counts))
    print('brand report (whole site, BRAND.md v2.2, report only; old lines never fail the default check):')
    for rel, counts in per_file:
        print('  %s: %d' % (rel, sum(counts.values()))
              + ('  (%s)' % ', '.join('%s %d' % kv for kv in sorted(counts.items())) if counts else ''))
    print('  total: %d' % sum(totals.values())
          + ''.join('\n    %s: %d' % kv for kv in sorted(totals.items(), key=lambda kv: -kv[1])))
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--base', default='origin/main', help='the ref the added lines are counted against (default origin/main)')
    ap.add_argument('--all', action='store_true', help='count off-guide values in the whole files; report only, exit 0')
    ap.add_argument('--diff', help='read a unified diff (-U0) from this file, or - for stdin, instead of running git')
    a = ap.parse_args(argv)
    if a.all:
        return report_all()
    if a.diff:
        text = sys.stdin.read() if a.diff == '-' else Path(a.diff).read_text(encoding='utf-8')
    else:
        text = git_diff(a.base)
        if text is None:
            print('error: base ref %r not found or git failed, so the added lines cannot be read (exit 2); '
                  'fetch it (fetch-depth 0) or pass --base' % a.base)
            return 2
    hunk_list = [h for h in hunks(text) if checked(h[0])]
    added = [x for h in hunk_list for x in h[2]]
    every = findings_for(hunk_list)
    found = [f for f in every if f[2] not in NOTE_ONLY]
    notes = [f for f in every if f[2] in NOTE_ONLY]
    for rel, n, what, value, near in notes:
        print('  note %s:%d: %s (better: %s)' % (rel, n, what, near))
    if found:
        print('BRAND: %d finding(s) on added lines in site/ (BRAND.md v2.2, values new to their hunk):' % len(found))
        for rel, n, what, value, near in found:
            print('  %s:%d: %s: %s (allowed: %s)' % (rel, n, what, value, near))
        return 1
    print('ok: %d added line(s) in site/ checked against BRAND.md v2.2, no new finding' % len(added)
          + (' (%d note(s) above, not failing)' % len(notes) if notes else ''))
    return 0


if __name__ == '__main__':
    sys.exit(main())
