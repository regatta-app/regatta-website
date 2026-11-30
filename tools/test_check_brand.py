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


def run(*lines):
    """(exit code, output) of the check on a diff that adds these lines."""
    path = Path(__file__).resolve().parent / '.test_diff.tmp'
    path.write_text(diff_of(*lines), encoding='utf-8')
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

    def test_no_site_line_is_ok(self):
        with contextlib.redirect_stdout(io.StringIO()):
            code = cb.main(['--diff', '/dev/null'])
        self.assertEqual(code, 0)


if __name__ == '__main__':
    unittest.main(verbosity=2)
