import tempfile
import unittest
from pathlib import Path

from reader import read_can_log


class TestReader(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp_dir.cleanup)

    def write_log(self, content):
        path = Path(self.temp_dir.name) / "test_log.csv"
        path.write_text(content, encoding="utf-8")
        return path

    def test_normal_columns(self):
        path = self.write_log(
            "timestamp,channel,can_id,data\n"
            "0.10,can1,1ab,abcd\n"
        )

        records = read_can_log(path)

        self.assertEqual(
            records,
            [(2, ["0.10", "CAN1", "1AB", "ABCD"])],
        )

    def test_reordered_columns(self):
        path = self.write_log(
            "data,can_id,timestamp,channel\n"
            "abcd,123,0.10,can1\n"
        )

        records = read_can_log(path)

        self.assertEqual(
            records,
            [(2, ["0.10", "CAN1", "123", "ABCD"])],
        )

    def test_duplicate_header(self):
        path = self.write_log(
            "timestamp,channel,can_id,data,data\n"
        )

        with self.assertRaises(ValueError):
            read_can_log(path)

    def test_missing_header(self):
        path = self.write_log(
            "timestamp,channel,can_id\n"
        )

        with self.assertRaises(ValueError):
            read_can_log(path)


if __name__ == "__main__":
    unittest.main()