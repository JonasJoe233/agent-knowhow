"""Regression checks for the tag extension used by the published skill."""
import importlib.util
from pathlib import Path
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "skill-creator-with-wiki"
spec = importlib.util.spec_from_file_location(
    "quick_validate", SKILL / "scripts" / "quick_validate.py"
)
validator = importlib.util.module_from_spec(spec)
spec.loader.exec_module(validator)


class TagValidationTests(unittest.TestCase):
    def validate(self, extra):
        with tempfile.TemporaryDirectory() as directory:
            Path(directory, "SKILL.md").write_text(
                "---\nname: example\ndescription: A focused example.\n"
                + extra + "\n---\n# Example\n", encoding="utf-8"
            )
            return validator.validate_skill(directory)

    def test_shipped_skill_passes(self):
        valid, message = validator.validate_skill(SKILL)
        self.assertTrue(valid, message)

    def test_skill_without_tag_extension_remains_valid(self):
        self.assertTrue(self.validate("")[0])

    def test_tag_list_is_accepted(self):
        self.assertTrue(self.validate("tags:\n  - example")[0])

    def test_malformed_tags_are_rejected(self):
        for extra in ("tags: example", "tags: []", "tags: [example, 7]",
                      "tags: ['']", "tags: null"):
            with self.subTest(extra=extra):
                valid, message = self.validate(extra)
                self.assertFalse(valid)
                self.assertIn("tags", message)

    def test_unknown_fields_are_still_rejected(self):
        valid, message = self.validate("tags: [example]\nunknown: value")
        self.assertFalse(valid)
        self.assertIn("Unexpected key", message)


if __name__ == "__main__":
    unittest.main()
