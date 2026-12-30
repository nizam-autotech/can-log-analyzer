import csv


def read_can_log(file_path):
    records = []

    with open(file_path, "r", newline="", encoding="utf-8-sig") as file:
        reader = csv.reader(file, strict=True)
        header = next(reader, None)

        if header is None:
            return records

        column_indexes = {}

        for index, name in enumerate(header):
            cleaned_name = name.strip().lower()

            if cleaned_name in column_indexes:
                raise ValueError(f"Duplicate column: {cleaned_name}")

            column_indexes[cleaned_name] = index

        required_columns = ["timestamp", "channel", "can_id", "data"]

        for name in required_columns:
            if name not in column_indexes:
                raise ValueError(f"Missing column: {name}")

        next_line = reader.line_num + 1

        for row in reader:
            line_number = next_line
            next_line = reader.line_num + 1

            if not row:
                continue

            if len(row) != len(header):
                print(f"Line {line_number} rejected: Incorrect number of columns")
                continue

            message = [
                row[column_indexes["timestamp"]].strip(),
                row[column_indexes["channel"]].strip().upper(),
                row[column_indexes["can_id"]].strip().upper(),
                row[column_indexes["data"]].strip().upper(),
            ]

            records.append((line_number, message))

    return records