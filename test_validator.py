import unittest

from validator import validate_can_log


class TestValidator(unittest.TestCase):

    def test_mixed_records(self):
        test_messages = [
            ["0.100", "can0", "123", "AABBCCDD"],
            ["0.200", "can0", "11223344"],
            ["0.300", "can1", "", "55667788"],
            ["0.400", "can1", "XYZ123", "99AABBCC"],
            ["0.500", "can0", "789", "DDEEFF00"],
        ]

        records = list(enumerate(test_messages, start=2))
        valid_messages = validate_can_log(records)

        self.assertEqual(
            valid_messages,
            [
                ["0.1", "CAN0", "123", "AABBCCDD"],
                ["0.5", "CAN0", "789", "DDEEFF00"],
            ],
        )

    def test_invalid_values(self):
        cases = [
            ["wrong", "CAN0", "123", "ABCD"],
            ["0.10", "CAN0", "20000000", "ABCD"],
            ["0.10", "CAN0", "123", "XYZ"],
            ["0.10", "CAN0", "123", "ABC"],
        ]

        for row in cases:
            with self.subTest(row=row):
                result = validate_can_log([(2, row)])
                self.assertEqual(result, [])


if __name__ == "__main__":
    unittest.main()