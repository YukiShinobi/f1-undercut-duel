import io
import unittest
from pathlib import Path

from undercut_duel import analyse, read_rows

SAMPLE = Path(__file__).with_name("example.csv").read_text(encoding="utf-8")
HEADER = SAMPLE.splitlines()[0] + "\n"


def run(data):
    return analyse(read_rows(io.StringIO(HEADER + data)))


class TestAnalysis(unittest.TestCase):
    def test_example(self):
        result = analyse(read_rows(io.StringIO(SAMPLE)))
        self.assertEqual(result["first_ahead_lap"], 23)

    def test_boundary(self):
        self.assertIsNone(run("2,91,90,1,0")["first_ahead_lap"])

    def test_invalid_scenario(self):
        with self.assertRaises(ValueError):
            run('1,90,89,1,0\n3,91,89,1,0')

    def test_bad_input(self):
        for data in ("", HEADER, HEADER + HEADER, HEADER + SAMPLE.splitlines()[1] + ",extra"):
            with self.subTest(data=data), self.assertRaises(ValueError):
                read_rows(io.StringIO(data))

    def test_missing_and_nonfinite_measurements(self):
        cells = SAMPLE.splitlines()[1].split(",")
        for value in ("", "NaN", "-inf", "inf"):
            cells[0] = value
            with self.subTest(value=value), self.assertRaises(ValueError):
                run(",".join(cells))


if __name__ == "__main__":
    unittest.main()
