from io import StringIO
import unittest

from aixstanzaparser import AIXStanzaParser


class SectionDelimiterTests(unittest.TestCase):
    def assert_round_trip(self, header, **kwargs):
        parser = AIXStanzaParser(**kwargs)
        source = f"{header}\n\tllu = yes\n\n"
        parser.read_string(source)
        self.assertEqual(parser.sections(), ["llvupdate"])
        self.assertEqual(parser["llvupdate"]["llu"], "yes")

        output = StringIO()
        parser.write(output)
        self.assertEqual(output.getvalue(), source)

    def test_default_stanza(self):
        self.assert_round_trip("llvupdate:")

    def test_custom_section_end(self):
        self.assert_round_trip("llvupdate;", sectionEnd=";")

    def test_independent_section_markers(self):
        self.assert_round_trip("<llvupdate>", sectionBegin="<", sectionEnd=">")
