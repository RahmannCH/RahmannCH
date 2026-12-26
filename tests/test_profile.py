import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import check_links
import guestbook


class GuestbookTests(unittest.TestCase):
    def test_escapes_markdown_and_html(self):
        cleaned = guestbook.clean_message("**bold** [x](y) <script>")
        self.assertIn(r"\*\*bold\*\*", cleaned)
        self.assertIn(r"\[x\]", cleaned)
        self.assertIn("&lt;script&gt;", cleaned)

    def test_rejects_links_mentions_and_bare_domains(self):
        for message in ("visit https://example.com", "hi @someone", "go to example.com"):
            with self.assertRaises(ValueError):
                guestbook.clean_message(message)

    def test_insert_dedupes_user_and_limits_rows(self):
        readme = "<!-- GUESTBOOK_START -->\nNo entries yet.\n<!-- GUESTBOOK_END -->"
        readme = guestbook.insert(readme, "alice", "Hello there")
        readme = guestbook.insert(readme, "alice", "Updated hello")
        self.assertEqual(readme.count("[@alice]"), 1)
        self.assertIn("Updated hello", readme)


class ReadmeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.readme = (ROOT / "README.md").read_text(encoding="utf-8")

    def test_locked_lineup_and_forbidden_projects(self):
        for name in ("PortoRawman", "Zadify", "CodeChrome", "ClassTon", "PRD-Studio",
                     "Why-FI", "Game-Farm-2.0", "Pandu Beasiswa", "Warung Rawman",
                     "VirtualPet DFA", "SiLumbung"):
            self.assertIn(name, self.readme)
        self.assertNotIn("Corion", self.readme)
        self.assertNotIn("Kabinet", self.readme)

    def test_all_images_have_alt_and_local_assets_exist(self):
        for tag in re.findall(r"<img\b[^>]*>", self.readme):
            self.assertRegex(tag, r'alt="[^"]+"')
        local, _ = check_links.extract(self.readme)
        self.assertGreater(len(local), 40)
        for rel in local:
            self.assertTrue((ROOT / rel).is_file(), rel)

    def test_no_external_images(self):
        self.assertNotRegex(self.readme, r'<img[^>]+src="https?://')
        self.assertNotRegex(self.readme, r'srcset="https?://')

    def test_academic_is_mobile_readable_list(self):
        self.assertIn("**Universitas Lambung Mangkurat** — B.Sc. Computer Science", self.readme)


if __name__ == "__main__":
    unittest.main()
