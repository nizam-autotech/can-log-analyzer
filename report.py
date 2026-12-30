def generate_report(messages, results, timing_results):
    print(" CAN LOG PARSER REPORT")
    print("-----------------------")
    print(f"TOTAL NUMBER OF MESSAGES : {len(messages)}")
    print(f"TOTAL UNIQUE ID : {len(results)}")

    for can_id, count in results.items():
        print(f"ID : {can_id} , Count : {count}")

    print(" CAN MESSAGE TIMING")
    print("--------------------")

    for message_key, values in timing_results.items():
        for interval in values:
            print(f"{message_key}: {interval:.3f} seconds")


def report_timing_stats(stats):
    print("\nCAN TIMING STATISTICS")
    print("---------------------")

    if not stats:
        print("Not enough messages to calculate intervals.")
        return

    for key, values in stats.items():
        channel, can_id = key

        print(f"\nChannel: {channel} | CAN ID: {can_id}")
        print(f"Minimum: {values['min']:.3f} seconds")
        print(f"Maximum: {values['max']:.3f} seconds")
        print(f"Average: {values['average']:.3f} seconds")