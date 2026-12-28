import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
import zipfile


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "megatext"


def run(script, *arguments):
    return subprocess.run(
        [sys.executable, "-B", SKILL / "scripts" / script, *arguments],
        capture_output=True,
    )


class TypographyTests(unittest.TestCase):
    def invoke(self, source, config=None, suffix=".txt"):
        with tempfile.TemporaryDirectory() as temporary:
            path = Path(temporary) / ("input" + suffix)
            path.write_bytes(source.encode())
            if config is None:
                result = run("finish.py", path)
            else:
                config_path = path.with_suffix(".json")
                config_path.write_text(json.dumps(config), encoding="utf-8")
                result = run("finish.py", path, "--config", config_path)
            self.assertEqual(path.read_bytes(), source.encode())
            return result

    def test_exact_quote_unicode_and_url(self):
        quote = '«И  е\u0308ще...»'
        url = 'https://example.org/a_(b)?T=X#section'
        text = f'Это  тест. {quote}\nСсылка: {url}\n{quote}'
        result = self.invoke(text, {"protected_quotes": [quote]})
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.decode(), text.replace("Это  тест.", "Это тест."))

    def test_markdown_preserves_structure_and_crlf(self):
        rows = [
            "---", "title: \"A  B\"", "---", "", "## Раздел", "",
            "Это  пример.  ", 'Цитата: «Да  ладно».', "",
            "[Тут](docs/a_(b).md#Case)", "[ref]: <docs/A (b).md>", "",
            "| a | b |", "| --- | --- |", "| x  y | 001 |", "",
            "~~~sh", "printf 'a  b'", "~~~", "", "    code  with  spaces", "",
        ]
        source = "\r\n".join(rows)
        expected = source.replace("Это  пример.", "Это пример.")
        result = self.invoke(source, {"prose_lines": [7, 8], "protected_quotes": ["«Да  ладно»"]}, ".md")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.decode(), expected)
        repeated = self.invoke(expected, {"prose_lines": [7, 8], "protected_quotes": ["«Да  ладно»"]}, ".md")
        self.assertEqual(repeated.returncode, 0, repeated.stderr)
        self.assertEqual(repeated.stdout.decode(), expected)

    def test_markdown_unselected_or_markup_line_fails_without_output(self):
        source = 'Это  текст.\n[Тут](foo_(bar).md)'
        for config in (None, {"prose_lines": [1, 2]}, {"prose_lines": [99]}, {"prose_lines": [True]}):
            with self.subTest(config=config):
                result = self.invoke(source, config, ".md")
                self.assertNotEqual(result.returncode, 0)
                self.assertEqual(result.stdout, b"")

    def test_missing_or_changed_cross_line_quote_fails_without_output(self):
        source = 'Это  начало.\r\nИ  конец.'
        for quote in ("Другой текст", source):
            with self.subTest(quote=quote):
                result = self.invoke(source, {"protected_quotes": [quote], "prose_lines": [1]}, ".md")
                self.assertNotEqual(result.returncode, 0)
                self.assertEqual(result.stdout, b"")

    def test_version_and_ambiguous_suffix_survive_in_prose(self):
        result = self.invoke("Пакет v2.4.1-3 на iPhone 5с. Вес 5кг.")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.decode(), "Пакет v2.4.1-3 на iPhone 5с. Вес 5 кг.")

    def test_compare_spots_deadline_and_separate_fee(self):
        with tempfile.TemporaryDirectory() as temporary:
            before, after = (Path(temporary) / name for name in ("before.txt", "after.txt"))
            before.write_text("До пятницы включительно. Выезд оплачивается отдельно.", encoding="utf-8")
            after.write_text("До пятницы. Выезд входит в цену.", encoding="utf-8")
            result = run("compare.py", before, after)
        self.assertEqual(result.returncode, 0, result.stderr)
        changes = {(change["kind"], change["change"]) for change in json.loads(result.stdout)}
        self.assertIn(("граница срока", "пропало"), changes)
        self.assertIn(("состав суммы: отдельно", "пропало"), changes)
        self.assertIn(("состав суммы: входит", "появилось"), changes)

    def test_upstream_typography_selftest(self):
        result = run("milchin.py", "--selftest")
        self.assertEqual(result.returncode, 0, result.stdout.decode())
        self.assertIn(b"105 PASS, 0 FAIL", result.stdout)

    def test_compare_spots_lost_condition_and_changed_number(self):
        with tempfile.TemporaryDirectory() as temporary:
            path = Path(temporary)
            before, after = path / "before.txt", path / "after.txt"
            before.write_text("Если зал подтвердят, возможно, примем до 12 заявок.", encoding="utf-8")
            after.write_text("Мы примем 14 заявок.", encoding="utf-8")
            result = run("compare.py", before, after)
        self.assertEqual(result.returncode, 0, result.stderr)
        changes = json.loads(result.stdout)
        self.assertTrue(any(r["kind"] == "условие" and r["change"] == "пропало" for r in changes))
        self.assertTrue(any(r["kind"] == "возможность" and r["change"] == "пропало" for r in changes))
        self.assertTrue(any(r["kind"] == "число" and r["value"] == "14" for r in changes))


class PackageTests(unittest.TestCase):
    def test_license_and_vendored_hashes(self):
        manifest = json.loads((SKILL / "licenses/sources.json").read_text())
        self.assertEqual(len(manifest["skills"]), 8)
        for skill in manifest["skills"]:
            with self.subTest(skill=skill["slug"]):
                self.assertEqual(hashlib.sha256((SKILL / skill["license"]).read_bytes()).hexdigest(),
                                 skill["license_sha256"])
                for item in skill["copied"]:
                    self.assertEqual(hashlib.sha256((SKILL / item["path"]).read_bytes()).hexdigest(), item["sha256"])
        item = manifest["typograf_license"]
        self.assertEqual(hashlib.sha256((SKILL / item["path"]).read_bytes()).hexdigest(), item["sha256"])

    def test_cover_is_original(self):
        self.assertEqual(hashlib.sha256((SKILL / "assets/cover.jpg").read_bytes()).hexdigest(),
                         "25c7f3394f620516548031f41632521d4f3c587efb8abd17ce33b1f83204f9db")

    def test_archive_matches_skill_and_excludes_development_files(self):
        with zipfile.ZipFile(ROOT / "megatext.zip") as archive:
            self.assertIsNone(archive.testzip())
            expected = {
                file.relative_to(ROOT).as_posix()
                for file in SKILL.rglob("*")
                if file.is_file() and not any(part.startswith(".") or part == "__pycache__"
                                             for part in file.relative_to(SKILL).parts)
            }
            self.assertEqual(set(archive.namelist()), expected)
            self.assertEqual([name for name in archive.namelist() if name.endswith("/SKILL.md")],
                             ["megatext/SKILL.md"])
            for name in expected:
                self.assertEqual(archive.read(name), (ROOT / name).read_bytes())


if __name__ == "__main__":
    unittest.main()
