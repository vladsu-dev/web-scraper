import unittest

from scraper import get_description, make_filename


class MakeFilenameTests(unittest.TestCase):
    def test_strips_punctuation_and_replaces_spaces(self):
        self.assertEqual(make_filename("Sapiens: A Brief History!"), "Sapiens_A_Brief_History.txt")

    def test_keeps_digits_and_hyphens(self):
        self.assertEqual(make_filename("Catch-22"), "Catch22.txt")

    def test_trims_surrounding_whitespace(self):
        self.assertEqual(make_filename("  Set Me Free  "), "Set_Me_Free.txt")


class GetDescriptionTests(unittest.TestCase):
    def test_extracts_paragraph_after_description_header(self):
        html = b'''
            <div id="product_description" class="sub-header"><h2>Product description</h2></div>
            <p>  A story about a curious developer.  </p>
        '''
        self.assertEqual(get_description(html), "A story about a curious developer.")

    def test_returns_none_without_description_header(self):
        self.assertIsNone(get_description(b"<p>No description here</p>"))

    def test_returns_none_when_header_has_no_paragraph(self):
        html = b'<div id="product_description"></div><div>Next block</div>'
        self.assertIsNone(get_description(html))


if __name__ == "__main__":
    unittest.main()
