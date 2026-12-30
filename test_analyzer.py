import unittest
from decimal import Decimal

from analyzer import (
    analyze_can_messages,
    analyze_message_timing,
    calculate_timing_stats,
)


class TestAnalyzer(unittest.TestCase):

    def setUp(self):
        self.messages = [
            ["0.10", "CAN1", "123", "ABCD"],
            ["0.20", "CAN1", "123", "1122"],
            ["0.35", "CAN1", "123", "3344"],
            ["0.55", "CAN1", "123", "5566"],
        ]

    def test_frequency(self):
        results = analyze_can_messages(self.messages)

        self.assertEqual(results["123"], 4)

    def test_timing_intervals(self):
        intervals = analyze_message_timing(self.messages)

        self.assertEqual(
            intervals[("CAN1", "123")],
            [
                Decimal("0.10"),
                Decimal("0.15"),
                Decimal("0.20"),
            ],
        )

    def test_timing_statistics(self):
        intervals = analyze_message_timing(self.messages)
        stats = calculate_timing_stats(intervals)

        values = stats[("CAN1", "123")]

        self.assertEqual(values["min"], Decimal("0.10"))
        self.assertEqual(values["max"], Decimal("0.20"))
        self.assertEqual(values["average"], Decimal("0.15"))

    def test_single_message(self):
        intervals = analyze_message_timing(
            [self.messages[0]]
        )

        self.assertEqual(intervals, {})


if __name__ == "__main__":
    unittest.main()