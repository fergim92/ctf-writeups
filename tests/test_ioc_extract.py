import unittest

from tools.ioc_extract import extract_iocs, render_markdown


class IocExtractTests(unittest.TestCase):
    def test_extracts_common_iocs(self):
        text = (
            "GET http://updates.example-lab.test/payload.bin src=10.10.5.23 "
            "hash=aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa "
            "user=analyst@example.org"
        )
        iocs = extract_iocs(text)
        self.assertIn("10.10.5.23", iocs["ipv4"])
        self.assertIn("http://updates.example-lab.test/payload.bin", iocs["url"])
        self.assertIn("analyst@example.org", iocs["email"])
        self.assertIn("aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa", iocs["sha256"])

    def test_markdown_render(self):
        report = render_markdown({"ipv4": ["198.51.100.77"]})
        self.assertIn("IOC extraction", report)
        self.assertIn("198.51.100.77", report)


if __name__ == "__main__":
    unittest.main()
