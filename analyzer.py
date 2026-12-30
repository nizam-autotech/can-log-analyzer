from decimal import Decimal


def analyze_can_messages(messages):
    frequency = {}

    for row in messages:
        can_id = row[2]

        if can_id in frequency:
            frequency[can_id] += 1
        else:
            frequency[can_id] = 1

    return frequency


def analyze_message_timing(messages):
    timestamps = {}
    intervals = {}

    for row in messages:
        timestamp = Decimal(row[0])
        key = (row[1], row[2])

        if key not in timestamps:
            timestamps[key] = []

        timestamps[key].append(timestamp)

    for key, times in timestamps.items():
        times.sort()

        if len(times) < 2:
            continue

        intervals[key] = []

        for index in range(1, len(times)):
            interval = times[index] - times[index - 1]
            intervals[key].append(interval)

    return intervals


def calculate_timing_stats(intervals):
    stats = {}

    for key, values in intervals.items():
        stats[key] = {
            "min": min(values),
            "max": max(values),
            "average": sum(values) / len(values),
        }

    return stats
def filter_messages_by_id(messages, can_id):
    filtered_messages = []

    for row in messages:
        if row[2] == can_id:
            filtered_messages.append(row)

    return filtered_messages