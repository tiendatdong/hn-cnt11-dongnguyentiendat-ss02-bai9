def parse_hour(text):
    text = text.strip()
    if len(text) != 5 or text[2] != ":":
        return None
    if not all(char in "0123456789" for char in text[:2] + text[3:]):
        return None
    hour = int(text[:2])
    minute = int(text[3:])

    if hour < 0 or hour > 23:
        return None

    if minute < 0 or minute > 59:
        return None

    return hour


def count_by_hour(times):
    counts = [0] * 24
    invalid_count = 0
    for time_text in times:
        hour = parse_hour(time_text)

        if hour is None:
            invalid_count += 1
        else:
            counts[hour] += 1

    return counts, invalid_count


def peak_hour_message(times):
    counts, invalid_count = count_by_hour(times)

    if sum(counts) == 0:
        return (
            f"Chưa có đơn hàng hợp lệ. "
            f"Bỏ qua {invalid_count} dòng lỗi."
        )

    peak_hour = 0

    for hour in range(1, 24):
        if counts[hour] > counts[peak_hour]:
            peak_hour = hour

    return (
        f"Giờ cao điểm: {peak_hour:02d}:00 - "
        f"{peak_hour:02d}:59 "
        f"({counts[peak_hour]} đơn). "
        f"Bỏ qua {invalid_count} dòng lỗi."
    )

if __name__ == "__main__":
    times = [
        "20:15", " 09:05 ", "20:47",
        "13:30", "24:10", "21:02",
        "07:60", "9:05", "20:30"
    ]

    print(
        'parse_hour(" 09:05 "):',
        parse_hour(" 09:05 "),
        '| parse_hour("24:10"):',
        parse_hour("24:10")
    )

    counts, invalid_count = count_by_hour(times)

    print(
        "Số đơn lúc 20 giờ:",
        counts[20],
        "| số dòng lỗi:",
        invalid_count
    )

    print(peak_hour_message(times))

    print(peak_hour_message([
        "13:10", "08:00", "13:55", "08:30"
    ]))

    print(peak_hour_message([
        "00:15", "00:30", "01:10", "01:20"
    ]))

    print(peak_hour_message([
        "24:10", "07:60"
    ]))

    print(peak_hour_message([]))
