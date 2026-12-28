"""Regression checks for the project navigation generated from both READMEs."""
import unittest
from xml.etree import ElementTree

from generate_project_tree import ROOT, parse_readme, render


class ProjectTreeTests(unittest.TestCase):
    def test_bilingual_project_sets_and_valid_svg(self):
        names = []
        for lang, filename in (("ru", "README.md"), ("en", "README.en.md")):
            roots = parse_readme((ROOT / filename).read_text(encoding="utf-8"))
            rows = [item for groups in roots.values() for projects in groups.values() for item in projects]
            repos = [repo for _, repo in rows]
            self.assertTrue(repos)
            self.assertEqual(len(repos), len(set(repos)))
            names.append(set(repos))
            svg = ElementTree.fromstring(render(roots, lang))
            self.assertEqual(svg.attrib["role"], "img")
            self.assertEqual(svg.tag, "{http://www.w3.org/2000/svg}svg")
            rendered = "".join(svg.itertext())
            for label, _ in rows:
                self.assertIn(label, rendered)
        self.assertEqual(names[0], names[1])

    def test_new_project_is_included_without_updating_generator(self):
        document = '''
<details>
<summary><strong>Backend</strong></summary>
### APIs
| [New project](https://github.com/DarkSwordman999/new-project) | Details |
</details>
'''
        parsed = parse_readme(document)
        self.assertEqual(parsed["Backend"]["APIs"], [("New project", "new-project")])
        self.assertIn("New project", render(parsed, "en"))


if __name__ == "__main__":
    unittest.main()
