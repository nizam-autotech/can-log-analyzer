import argparse
import csv
import re

from reader import read_can_log
from validator import validate_can_log
from analyzer import (
    analyze_can_messages,
    analyze_message_timing,
    calculate_timing_stats,
    filter_messages_by_id,
)
from report import generate_report, report_timing_stats


def parse_can_id(value):
    if not re.fullmatch(r"(?:0[xX])?[0-9a-fA-F]+", value):
        raise argparse.ArgumentTypeError("CAN ID must be hexadecimal")

    can_id = int(value, 16)

    if can_id > 0x1FFFFFFF:
        raise argparse.ArgumentTypeError("CAN ID exceeds the 29-bit limit")

    return format(can_id, "X")


def parse_arguments():
    parser = argparse.ArgumentParser(
        description="Read, validate and analyze CAN log files."
    )

    parser.add_argument(
        "file_path",
        nargs="?",
        help="Path to the CAN log file",
    )

    parser.add_argument(
        "--id",
        type=parse_can_id,
        help="Analyze only messages with this hexadecimal CAN ID",
    )

    return parser.parse_args()


def main():
    args = parse_arguments()

    if args.file_path:
        file_path = args.file_path
    else:
        file_path = input("Enter CAN log File Path : ").strip().strip('"')

    try:
        records = read_can_log(file_path)

    except FileNotFoundError:
        print(f"Could not find the file: {file_path}")
        return

    except (OSError, ValueError, csv.Error) as error:
        print(f"Could not read log file: {error}")
        return

    valid_messages = validate_can_log(records)

    if not valid_messages:
        print("No valid messages found.")
        return

    if args.id is not None:
        valid_messages = filter_messages_by_id(valid_messages, args.id)

        if not valid_messages:
            print(f"No messages found for CAN ID {args.id}.")
            return

    results = analyze_can_messages(valid_messages)
    timing_results = analyze_message_timing(valid_messages)
    stats = calculate_timing_stats(timing_results)

    generate_report(valid_messages, results, timing_results)
    report_timing_stats(stats)


if __name__ == "__main__":
    main()