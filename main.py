import csv

from reader import read_can_log
from validator import validate_can_log
from analyzer import (
    analyze_can_messages,
    analyze_message_timing,
    calculate_timing_stats,
)
from report import generate_report, report_timing_stats


def main():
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

    results = analyze_can_messages(valid_messages)
    timing_results = analyze_message_timing(valid_messages)
    stats = calculate_timing_stats(timing_results)

    generate_report(valid_messages, results, timing_results)
    report_timing_stats(stats)


if __name__ == "__main__":
    main()