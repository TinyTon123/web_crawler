import unittest
from crawl import get_urls_from_html, normalize_url


class TestCrawl(unittest.TestCase):
    def test_normalize_url(self):
        values = (
            "https://blog.boot.dev/path",
            "https://blog.boot.dev/path/",
            "http://blog.boot.dev/path/",
            "http://blog.boot.dev/path",
            "//www.blog.boot.dev/path",
            "//www.blog.boot.dev/path/",
            "//blog.boot.dev/path",
            "blog.boot.dev/path"
        )
        expected = "blog.boot.dev/path"
        for input_url in values:
            with self.subTest(name=input_url):
                actual = normalize_url(input_url)
                self.assertEqual(actual, expected)

    def test_get_urls_from_html_absolute(self):
        input_result = (
            (
                '<html><body><a href="https://blog.boot.dev"><span>Boot.dev></span></a></body></html>',
                "https://blog.boot.dev",
                ["https://blog.boot.dev"]
            ),
            (
                """
                <p class="story">
                Once upon a time there were three little sisters; and their names were
                <a class="sister" href="http://example.com/elsie" id="link1">
                    Elsie
                </a>
                ,
                <a class="sister" href="http://example.com/lacie" id="link2">
                    Lacie
                </a>
                and
                <a class="sister" href="http://example.com/tillie" id="link3">
                    Tillie
                </a>
                ; and they lived at the bottom of a well.
                </p>
                """,
                "http://example.com/",
                ["http://example.com/elsie", "http://example.com/lacie", "http://example.com/tillie"]
            ),
            (
                """
                <a class="sister" href="/elsie" id="link1">
                    Elsie
                </a>
                ,
                <a class="sister" href="/lacie/main.html" id="link2">
                    Lacie
                </a>
                and
                <a class="sister" href="/tillie" id="link3">
                    Tillie
                </a>
                """,
                "http://abcd.ge/",
                ["http://abcd.ge/elsie", "http://abcd.ge/lacie/main.html", "http://abcd.ge/tillie"]
            ),
            ("", "http://kjlmn.net/", [])
        )
        for item in input_result:
            html, base_url, expected_result = item
            with self.subTest(name=base_url):
                actual = get_urls_from_html(html, base_url)
                self.assertEqual(actual, expected_result)

    def test_get_urls_from_html_absolute1(self):
        input_url = "https://blog.boot.dev"
        input_body = '<html><body><a href="https://blog.boot.dev"><span>Boot.dev></span></a></body></html>'
        actual = get_urls_from_html(input_body, input_url)
        expected = ["https://blog.boot.dev"]
        self.assertEqual(actual, expected)

    def test_get_urls_from_html_absolute2(self):
        input_url = "https://blog.boot.dev"
        input_body = '<html><body><a href="https://blog.boot.dev"><span>Boot.dev></span></a></body></html>'
        actual = get_urls_from_html(input_body, input_url)
        expected = ["https://blog.boot.dev"]
        self.assertEqual(actual, expected)

    def test_get_urls_from_html_absolute3(self):
        input_url = "https://blog.boot.dev"
        input_body = '<html><body><a href="https://blog.boot.dev"><span>Boot.dev></span></a></body></html>'
        actual = get_urls_from_html(input_body, input_url)
        expected = ["https://blog.boot.dev"]
        self.assertEqual(actual, expected)

    def test_get_urls_from_html_absolute4(self):
        input_url = "https://blog.boot.dev"
        input_body = '<html><body><a href="https://blog.boot.dev"><span>Boot.dev></span></a></body></html>'
        actual = get_urls_from_html(input_body, input_url)
        expected = ["https://blog.boot.dev"]
        self.assertEqual(actual, expected)

    def test_get_urls_from_html_absolute5(self):
        input_url = "https://blog.boot.dev"
        input_body = '<html><body><a href="https://blog.boot.dev"><span>Boot.dev></span></a></body></html>'
        actual = get_urls_from_html(input_body, input_url)
        expected = ["https://blog.boot.dev"]
        self.assertEqual(actual, expected)

if __name__ == "__main__":
    unittest.main()


