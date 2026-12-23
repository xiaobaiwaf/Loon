"""Offline fixtures. Requires Python 3 and jq. No Loon profile or account is read."""
import json
from pathlib import Path
import re
import subprocess
import unittest

PLUGIN = Path(__file__).resolve().parents[1] / "Plugins" / "CoolApk" / "CoolApk.lpx"
TEXT = PLUGIN.read_text(encoding="utf-8")
RULE = re.compile(
    r'response if \$\{url\} ~= /(.+?)/i && \$\{response.status\} == 200 && '
    r'\$\{(\w+)\} == true then response\.json\.jq\(`([^`]+)`\)'
)
RULES = [(re.compile(pattern, re.I), toggle, query)
         for pattern, toggle, query in RULE.findall(TEXT)]
BASE = "https://api.coolapk.com/v6/"
AD = {"entityTemplate": "sponsorCard", "id": 7}
POST = {"entityType": "feed", "title": "红包与广告", "entityId": 945, "message": "sponsorCard"}
REPLY = {"message": "没有 id 的正常评论"}

def select_rules(url):
    return [(toggle, query) for pattern, toggle, query in RULES if pattern.search(url)]

def apply_batch(query, bodies):
    result = subprocess.run(["jq", "-c", query], check=True, text=True, capture_output=True,
                            input="".join(json.dumps(body) + "\n" for body in bodies))
    return [json.loads(line) for line in result.stdout.splitlines()]

class CoolApkTests(unittest.TestCase):
    def check_filter(self, path, toggle, pairs):
        chosen = select_rules(BASE + path)
        self.assertEqual([t for t, q in chosen], [toggle])
        query = chosen[0][1]
        original, expected = zip(*pairs)
        actual = apply_batch(query, original)
        self.assertEqual(actual, list(expected))
        self.assertEqual(apply_batch(query, actual), actual)

    def test_scope(self):
        self.assertEqual(len(RULES), 4)
        self.assertEqual(TEXT.count("response if"), len(RULES))
        self.assertEqual(set(re.findall(r"^(\w+) = switch,true,", TEXT, re.M)),
                         {t for _, t, _ in RULES})
        self.assertEqual(re.findall(r"^hostname\s*=\s*(.*)$", TEXT, re.M), ["api.coolapk.com"])
        self.assertEqual(re.findall(r"^\[(.*)\]$", TEXT, re.M), ["Argument", "Rewrite", "Mitm"])
        for path in ("main/init", "main/indexV8", "main/indexV10", "main/dataList",
                     "page/dataList", "dataList", "feed/detail", "feed/replyList"):
            for suffix in ("", "?page=2", "/?k=x"):
                with self.subTest(path=path, suffix=suffix):
                    self.assertEqual(len(select_rules(BASE + path + suffix)), 1)
        for url in ("https://api.coolapk.com.invalid/v6/main/init",
                    "https://other.coolapk.com/v6/main/init", BASE+"main/initExtra",
                    BASE+"user/login?path=/feed/detail", BASE+"feed/detail/report",
                    BASE+"feed/replyListMore", BASE+"feed/publish", BASE+"search",
                    "https://example.org/?target=" + BASE + "main/init"):
            with self.subTest(url=url):
                self.assertFalse(select_rules(url))

    def test_startup(self):
        keep = [{"entityId": 944}, {"entityId": 6390}, {"entityId": 9450}, None, False, "945"]
        ads = [{"entityId": 945}, {"entityId": "945"}, {"entityType": "splashAd"},
               {"entityTemplate": "splashAdCard"}]
        self.check_filter("main/init", "splash", [
            ({"data": keep[:1]+ads+keep[1:], "meta": ads}, {"data": keep, "meta": ads}),
            ({"data": {"entityId": 945}}, {"data": {"entityId": 945}})])

    def test_timeline(self):
        keep = [POST, None, {}, 9, REPLY, {"entityTemplate": "imageScaleCard"}]
        ads = [AD, {"entityType": "ad"}, {"entityTemplate": "sponsorCardV2"},
               {"entityType": "feedAdCard"}, {"entityType": "advertisement"}]
        self.check_filter("main/indexV8?x=1", "timeline", [
            ({"data": ads + keep, "page": 3}, {"data": keep, "page": 3}),
            ({"data": [{"entities": [POST, AD]}, {"entities": None}]},
             {"data": [{"entities": [POST]}, {"entities": None}]}),
            ({"data": {"items": [POST, AD], "other": [AD]}},
             {"data": {"items": [POST], "other": [AD]}})])

    def test_detail(self):
        sample = {"title": "正常内容", "include_goods": [1], "include_goods_ids": "1",
                  "topReplyRows": [AD, REPLY], "hotReplyRows": [REPLY, AD],
                  "replyRows": [{"replyList": [AD, REPLY]}], "detailSponsorCard": [AD]}
        expected = {"title": "正常内容", "include_goods": [1], "include_goods_ids": "1",
                    "topReplyRows": [REPLY], "hotReplyRows": [REPLY],
                    "replyRows": [{"replyList": [REPLY]}]}
        self.check_filter("feed/detail?id=4", "discussion", [
            ({"data": sample}, {"data": expected}),
            ({"data": {"hotReplyRows": None}}, {"data": {"hotReplyRows": None}})])

    def test_replies(self):
        self.check_filter("feed/replyList", "discussion", [
            ({"data": [REPLY, AD, {"replyRows": [AD, REPLY]}]},
             {"data": [REPLY, {"replyRows": [REPLY]}]}),
            ({"data": {"list": [AD, REPLY], "next": "p2"}},
             {"data": {"list": [REPLY], "next": "p2"}})])

    def test_unrecognized_json(self):
        samples = [False, None, "", 25, [], {}, {"error": "expired"}, {"data": "unknown"},
                   {"data": False}, {"data": None}, {"data": []}, {"data": [None, 1, {}, "x"]},
                   {"data": {"items": {}, "replyList": None, "other": [AD]}}]
        for regex, _, query in RULES:
            with self.subTest(pattern=regex.pattern):
                self.assertEqual(apply_batch(query, samples), samples)

if __name__ == "__main__":
    unittest.main()
