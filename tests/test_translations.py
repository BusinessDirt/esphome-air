import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from scripts.validate_translations import validate


class TranslationTests(unittest.TestCase):
    def setUp(self):
        temporary = TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.directory = Path(temporary.name)
        (self.directory / "en.json").write_text('{"pressure": "Pressure"}')
        self.german = self.directory / "de.json"
        self.german.write_text('{"pressure": "Luftdruck"}')

    def test_translated_values(self):
        validate(self.directory)

    def test_missing_german(self):
        self.german.unlink()
        with self.assertRaisesRegex(ValueError, "missing de.json"):
            validate(self.directory)

    def test_invalid_catalogs(self):
        for content, message in [
            ('{"pressure": "A", "pressure": "B"}', "duplicate key"),
            ('{"pressure": " "}', "nonempty label"),
            ('{"pressure": 0}', "nonempty label"),
            ('{"humidity": "Feuchte"}', "missing .*pressure.*unexpected .*humidity"),
            ("[]", "nonempty object"),
        ]:
            with self.subTest(content=content):
                (self.directory / "extra.json").write_text(content)
                with self.assertRaisesRegex(ValueError, message):
                    validate(self.directory)
