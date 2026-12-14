import unittest
from datetime import date
from pathlib import Path


class MineTests(unittest.TestCase):
    raw: str = ""

    def test_calendar(self):
        import update

        rows = update.validate(self.raw)
        self.assertEqual(date.fromisoformat(rows[0][0]).weekday(), 6)
        self.assertTrue(134 <= len(rows) <= 140)
        for bad in (
            "",
            self.raw.replace("data-date=", "discard=", 1),
            self.raw.replace("data-level=", "discard=", 1),
        ):
            with self.assertRaises(ValueError):
                update.validate(bad)
        line = update.caption(rows)
        current = Path("README.md").read_bytes()
        changed = update.replace(current, line)
        self.assertEqual(update.replace(changed, line), changed)
        self.assertEqual(
            [s for s in changed.splitlines(True) if b"kontribusi**" not in s],
            [s for s in current.splitlines(True) if b"kontribusi**" not in s],
        )
        with self.assertRaises(ValueError):
            update.replace(current * 2, line)
        with self.assertRaises(ValueError):
            update.replace(b"", line)
        print(line)

    def test_render(self):
        import os
        from tempfile import TemporaryDirectory

        import update

        rows = update.validate(self.raw)
        with TemporaryDirectory(dir=os.environ.get("TMPDIR")) as temp:
            root = Path(temp)
            (root / "assets").mkdir()
            paths = ["README.md", "assets/mine.gif"]
            for f in paths:
                (root / f).write_bytes(Path(f).read_bytes())
            update.update(rows, root)
            before = [(root / f).read_bytes() for f in paths]
            update.update(rows, root)
            self.assertEqual(before, [(root / f).read_bytes() for f in paths])
            self.assertIn(update.caption(rows).encode(), before[0])


if __name__ == "__main__":
    from urllib.request import urlopen

    MineTests.raw = (
        urlopen(
            "https://github.com/users/Aftakaalovesavocado/contributions", timeout=25
        )
        .read()
        .decode()
    )
    unittest.main()
