#!/usr/bin/env python3
"""Self-test of tools/check_brand.py (standard library only). Run: python3 tools/test_check_brand.py"""
import importlib.util, io, contextlib, unittest
from pathlib import Path

_spec = importlib.util.spec_from_file_location('check_brand', Path(__file__).resolve().parent / 'check_brand.py')
cb = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(cb)


def diff_of(*lines):
    """A unified diff (-U0) that adds these lines to site/assets/site.css."""
    head = ['diff --git a/site/assets/site.css b/site/assets/site.css', '--- a/site/assets/site.css',
            '+++ b/site/assets/site.css', '@@ -1,0 +1,%d @@' % len(lines)]
    return '\n'.join(head + ['+' + ln for ln in lines]) + '\n'


def hunk_of(removed, added, rel='site/assets/site.css', at=18):
    """A unified diff (-U0) with one hunk that replaces the removed lines by the added ones in rel."""
    head = ['diff --git a/%s b/%s' % (rel, rel), '--- a/' + rel, '+++ b/' + rel,
            '@@ -%d,%d +%d,%d @@' % (at, len(removed), at, len(added))]
    return '\n'.join(head + ['-' + ln for ln in removed] + ['+' + ln for ln in added]) + '\n'


# site/assets/site.css on main, lines 16 and 18 (v2.1): Legacy --deep-12 and --light-90 share a line with allowed tints.
DEEP_LINE = (' --deep-82:rgba(7,24,51,.82);--deep-55:rgba(7,24,51,.55);--deep-45:rgba(7,24,51,.45);'
             '--deep-40:rgba(7,24,51,.4);--deep-12:rgba(7,24,51,.12);--deep-0:rgba(7,24,51,0);')
LIGHT_LINE = ' --light-45:rgba(243,246,251,.45);--light-40:rgba(243,246,251,.4);--light-90:rgba(243,246,251,.9);'


def run(*lines, diff=None):
    """(exit code, output) of the check on a diff that adds these lines (or on the diff given)."""
    path = Path(__file__).resolve().parent / '.test_diff.tmp'
    path.write_text(diff if diff is not None else diff_of(*lines), encoding='utf-8')
    out = io.StringIO()
    try:
        with contextlib.redirect_stdout(out):
            code = cb.main(['--diff', str(path)])
    finally:
        path.unlink()
    return code, out.getvalue()


class CheckBrand(unittest.TestCase):
    def assertFails(self, line, what):
        code, out = run(line)
        self.assertEqual(code, 1, out)
        self.assertIn(what, out)

    def test_clean_line_passes(self):
        code, out = run('.card{font:600 15px/1.6 "Inter",sans-serif;color:#0D3769;border-radius:10px;'
                        'border-bottom:1px solid #C3CFDF;letter-spacing:.06em}')
        self.assertEqual(code, 0, out)

    def test_weight_500_fails(self):
        self.assertFails('.a{font-weight:500}', 'font weight not 400 or 600')

    def test_weight_700_fails(self):
        self.assertFails('.a{font-weight:700}', 'font weight not 400 or 600')

    def test_retired_colour_fails(self):
        self.assertFails('.a{color:#C55A11}', 'retired colour')

    def test_off_scale_size_fails(self):
        self.assertFails('.a{font-size:18px}', 'font size off the scale')

    def test_orange_hover_fails(self):
        self.assertFails('.a:hover{color:#F05910}', 'orange on hover')

    def test_radius_8_fails(self):
        self.assertFails('.a{border-radius:8px}', 'corner radius off the guide')

    # v2.2: only values new to their hunk are findings
    def test_touching_a_legacy_line_passes(self):
        code, out = run(diff=hunk_of([DEEP_LINE], [DEEP_LINE.replace('--deep-0:rgba(7,24,51,0);', '')], at=16))
        self.assertEqual(code, 0, out)

    def test_removing_light_90_passes(self):
        code, out = run(diff=hunk_of([LIGHT_LINE], [' --light-45:rgba(243,246,251,.45);--light-40:rgba(243,246,251,.4);']))
        self.assertEqual(code, 0, out)

    def test_merging_deep_12_into_deep_10_passes(self):
        code, out = run(diff=hunk_of([DEEP_LINE], [DEEP_LINE.replace('--deep-12:rgba(7,24,51,.12);', '')], at=16))
        self.assertEqual(code, 0, out)

    def test_legacy_value_on_a_new_line_fails(self):
        self.assertFails('.a{background:rgba(243,246,251,.9)}', 'colour not in the guide')

    def test_legacy_value_added_twice_where_one_was_removed_fails_once(self):
        code, out = run(diff=hunk_of([LIGHT_LINE], [LIGHT_LINE, '.a{color:rgba(243,246,251,.9)}']))
        self.assertEqual(code, 1, out)
        self.assertIn('1 finding(s)', out)

    def test_legacy_value_removed_in_another_hunk_still_fails(self):
        diff = hunk_of([LIGHT_LINE], [' --light-45:rgba(243,246,251,.45);'], at=18) \
            + hunk_of([], ['.a{color:rgba(243,246,251,.9)}'], at=40).split('\n', 3)[3]
        code, out = run(diff=diff)
        self.assertEqual(code, 1, out)
        self.assertIn('site/assets/site.css:40', out)

    def test_new_allowed_tints_pass(self):
        code, out = run('.a{background:rgba(7,24,51,.82);box-shadow:0 0 0 1px rgba(13,55,105,.12),0 24px 60px -24px rgba(13,55,105,.35)}',
                        '.b{border-color:rgba(243,246,251,.45);color:rgba(243,246,251,.4);background:rgba(7,24,51,0)}',
                        '.c{text-shadow:0 1px 18px rgba(7,24,51,.45);background:rgba(7,24,51,.55)}')
        self.assertEqual(code, 0, out)

    def test_deep_12_typed_new_fails(self):
        self.assertFails('.a{background:rgba(7,24,51,.12)}', 'colour not in the guide')

    def test_privacy_h2_28_passes_only_on_privacy(self):
        for size in (28, 24):
            line = '.pp h2{font-size:%dpx}' % size
            code, out = run(diff=hunk_of([], [line], rel='site/privacy/index.html', at=56))
            self.assertEqual(code, 0, out)
            code, out = run(diff=hunk_of([], [line], rel='site/index.html', at=56))
            self.assertEqual(code, 1, out)
            self.assertIn('section title not 44', out)

    def test_no_site_line_is_ok(self):
        with contextlib.redirect_stdout(io.StringIO()):
            code = cb.main(['--diff', '/dev/null'])
        self.assertEqual(code, 0)


if __name__ == '__main__':
    unittest.main(verbosity=2)
