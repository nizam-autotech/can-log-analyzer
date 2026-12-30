import re
from decimal import Decimal


def validate_can_log(records):
    valid_messages = []

    for line_number, row in records:
        try:
            if len(row) != 4:
                raise ValueError("Incorrect number of fields")

            timestamp, channel, raw_id, data = row

            if not re.fullmatch(
                r"(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)", timestamp
            ):
                raise ValueError("Invalid timestamp")

            time_value = Decimal(timestamp)
            timestamp = format(time_value, "f")

            if "." in timestamp:
                timestamp = timestamp.rstrip("0").rstrip(".")

            if not channel:
                raise ValueError("Missing channel")

            if not re.fullmatch(r"(?:0[xX])?[0-9a-fA-F]+", raw_id):
                raise ValueError("Invalid hexadecimal CAN ID")

            can_id = int(raw_id, 16)

            if not 0 <= can_id <= 0x1FFFFFFF:
                raise ValueError("CAN ID out of range")

            if not re.fullmatch(r"[0-9a-fA-F]*", data):
                raise ValueError("Invalid hexadecimal payload")

            if len(data) % 2 != 0:
                raise ValueError("Payload must contain complete bytes")

            if len(data) > 128:
                raise ValueError("Payload exceeds 64 bytes")

            message = [
                timestamp,
                channel.upper(),
                format(can_id, "X"),
                data.upper(),
            ]

            valid_messages.append(message)

        except ValueError as error:
            print(f"Line {line_number} rejected: {error} | {row}")

    return valid_messages