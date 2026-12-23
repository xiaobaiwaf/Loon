"""Check the rule shapes and simulate URL and header matches without phone data."""
import re
import unittest
from pathlib import Path

PLUGIN = Path(__file__).resolve().parents[1] / 'Plugins/LOL/LOL.lpx'
TEXT = PLUGIN.read_text(encoding='utf-8')
DEFAULTS = {k: v == 'true' for k, v in re.findall(
    r'^(\w+) = switch,(true|false),type=boolean,tag=.+?,desc=.+$', TEXT, re.M)}
RULE = re.compile(
    r'request if \$\{(\w+)\} == true && \$\{url\} ~= /(.+?)/i'
    r"(?: && \(\$\{request.header\['User-Agent'\]\} ~= /(.+?)/i"
    r" \|\| \$\{request.header\['Referer'\]\} ~= /(.+?)/i\))?"
    r' then (reject(?:_dict)?\(200\))')
RULES = [RULE.fullmatch(line).groups() for line in TEXT.splitlines()
         if line.startswith('request if ')]
BASE = 'https://mlol.qt.qq.com/go/'
AD = 'https://us.l.qq.com/exapp'
IMAGE = 'https://ossweb-img.qq.com/upload/adw/image/123/20261222/' + 'ab12' * 8 + '.jpg'
UA = 'QTL/9.2.5 (iPhone)'
DIALOG = BASE + 'recommend/platstrongshell'
OPTIONAL = {'suggestions': ['club/match/get_ai_search_words', 'mlol_news/search/varcache_hotV12'],
            'rankings': ['customize_search/article_rank_tab', 'customize_search/article_rank'],
            'bottom': ['zone/bottomtab_tip']}


def actions(url, ua='', ref='', **options):
    flags = {**DEFAULTS, **options}
    return [action for key, pattern, agent, source, action in RULES
            if flags[key] and re.search(pattern, url, re.I)
            and (not agent or re.search(agent, ua, re.I) or re.search(source, ref, re.I))]


class LeagueTests(unittest.TestCase):
    def test_structure(self):
        self.assertEqual(re.findall(r'^\[(.+)\]$', TEXT, re.M), ['Argument', 'Rewrite', 'MitM'])
        self.assertEqual(DEFAULTS, dict(splash=True, popup=True, suggestions=False,
                                        rankings=False, bottom=False))
        self.assertEqual(len(RULES), 6)
        self.assertEqual(set(DEFAULTS), {r[0] for r in RULES})
        self.assertEqual(re.findall(r'^hostname = (.*)$', TEXT, re.M),
                         ['mlol.qt.qq.com, us.l.qq.com, ossweb-img.qq.com'])
        for line in TEXT.split('[Rewrite]')[1].split('[MitM]')[0].splitlines():
            if line and not line.startswith('#'):
                self.assertRegex(line, RULE)

    def test_splash(self):
        for url in [AD, AD + '?a=b', IMAGE, IMAGE.replace('.jpg', '.JPEG?x=2')]:
            with self.subTest(url=url):
                self.assertEqual(actions(url, ua=UA), ['reject(200)'])
                self.assertEqual(actions(url, ref=BASE), ['reject(200)'])
                self.assertEqual(actions(url, ua=UA, ref=BASE, splash=False), [])
                self.assertEqual(actions(url), [])
                self.assertEqual(actions(url, ua='OtherQTL/9', ref='https://mlol.qt.qq.com.invalid/'), [])

    def test_dialog(self):
        for tail in ['', '/', '?show=1', '/?show=1']:
            self.assertEqual(actions(DIALOG + tail), ['reject_dict(200)'])
            self.assertEqual(actions(DIALOG + tail, popup=False), [])

    def test_optional_switches(self):
        for flag, paths in OPTIONAL.items():
            for path in paths:
                with self.subTest(path=path):
                    self.assertEqual(actions(BASE + path), [])
                    for k in OPTIONAL:
                        self.assertEqual(actions(BASE + path + '?page=1', **{k: True}),
                                         ['reject_dict(200)'] if k == flag else [])

    def test_near_misses(self):
        urls = [AD + 's', AD + '/extra', IMAGE + '.bak', IMAGE.replace('/adw/', '/article/'),
                IMAGE.replace('20261222', '1222'), DIALOG + 'Extra', DIALOG + '/details',
                DIALOG.replace('mlol.qt.qq.com', 'mlol.qt.qq.com.invalid'),
                'https://example.org/?target=' + DIALOG, BASE + 'recommend/news',
                BASE + 'club/match/detail', BASE + 'customize_search/article_rank_detail',
                BASE + 'zone/bottomtab', BASE + 'mlol_news/search/query', BASE + 'user/login']
        for url in urls:
            with self.subTest(url=url):
                self.assertEqual(actions(url, UA, BASE, **dict.fromkeys(OPTIONAL, True)), [])


if __name__ == '__main__':
    unittest.main()
