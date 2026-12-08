import unittest

from check_links import classify, extract_links, is_real_move


class TestExtract(unittest.TestCase):
    def test_finds_links_in_order_without_duplicates(self):
        md = "- [A](https://a.com) - x\n- [B](https://b.com/p) - y\n[A again](https://a.com)"
        self.assertEqual(extract_links(md), ["https://a.com", "https://b.com/p"])

    def test_skips_badges_and_code_examples(self):
        md = "[![Awesome](https://awesome.re/badge.svg)](https://awesome.re) `- [Name](https://link) - verdict`"
        self.assertEqual(extract_links(md), [])

    def test_ignores_relative_links(self):
        self.assertEqual(extract_links("[guide](CONTRIBUTING.md) [m](momentum/)"), [])


class TestMove(unittest.TestCase):
    def test_https_www_and_trailing_slash_are_not_moves(self):
        self.assertFalse(is_real_move("http://example.com", "https://www.example.com/"))

    def test_new_host_or_path_is_a_move(self):
        self.assertTrue(is_real_move("https://docs.old.com/guide", "https://docs.new.com/guide"))
        self.assertTrue(is_real_move("https://example.com/a", "https://example.com/b"))


class TestClassify(unittest.TestCase):
    def test_gone_is_dead(self):
        self.assertEqual(classify(404), "DEAD")
        self.assertEqual(classify(410), "DEAD")

    def test_network_error_is_dead(self):
        self.assertEqual(classify(None, "Name or service not known"), "DEAD")

    def test_bot_walls_and_server_errors_are_unsure(self):
        for code in (403, 429, 999, 503):
            self.assertEqual(classify(code), "UNSURE")

    def test_success_is_ok(self):
        self.assertEqual(classify(200), "OK")


if __name__ == "__main__":
    unittest.main()
