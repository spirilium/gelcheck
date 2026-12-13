import tempfile
import unittest
from pathlib import Path

from gelcheck import draw_gel, read_lanes


class GelCheckTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.folder = Path(tmp.name)

    def parse(self, text):
        path = self.folder / "input.csv"
        path.write_text(text, encoding="utf-8")
        return read_lanes(path)

    def test_course_examples(self):
        lanes = read_lanes(Path(__file__).parent / "examples" / "lanes.csv")
        self.assertEqual(list(lanes), [f"L{i}" for i in range(1, 10)])
        self.assertEqual(list(map(sum, lanes.values())), [2686]*4 + [4361]*5)

    def test_duplicate_names(self):
        with self.assertRaises(ValueError):
            self.parse("lane,sizes_bp\nA,1\nA,2")

    def test_invalid_sizes(self):
        for value in ("0", "-1", "1.5", "2;", "missing", ""):
            with self.subTest(value=value), self.assertRaises(ValueError):
                self.parse("lane,sizes_bp\nA," + value)

    def test_empty_or_wrong_columns(self):
        for table in ("", "lane,sizes_bp\n", "lane,size\nA,1", "lane,sizes_bp\nA,2,3"):
            with self.assertRaises(ValueError):
                self.parse(table)

    def test_axis_includes_smallest_band(self):
        ax = draw_gel({"L3": [2635, 51]}).axes[0]
        self.assertEqual(ax.get_yscale(), "log")
        self.assertLess(ax.get_ylim()[0], 51)
        self.assertGreater(ax.get_ylim()[1], 2635)
        self.assertEqual([line.get_segments()[0][0][1] for line in ax.collections], [51, 2635])

    def test_repeated_size_counts_twice(self):
        fig = draw_gel({"A": [100, 100]})
        self.assertEqual(len(fig.axes[0].collections), 1)
        self.assertIn("200", [t.get_text() for t in fig.texts])

    def test_png(self):
        output = self.folder / "plot.png"
        draw_gel({"A": [1024]}).savefig(output)
        self.assertTrue(output.read_bytes().startswith(b"\x89PNG"))


if __name__ == "__main__":
    unittest.main()
