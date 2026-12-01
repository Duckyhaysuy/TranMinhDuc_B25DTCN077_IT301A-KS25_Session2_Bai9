CHU_SO = "0123456789"


def parse_hour(text):
    if not isinstance(text, str):
        return None
    text = text.strip()                     

    if len(text) != 5 or text[2] != ":":
        return None
    hour_part, minute_part = text[:2], text[3:]
    if not all(c in CHU_SO for c in hour_part + minute_part):
        return None

    hour, minute = int(hour_part), int(minute_part)
    if hour > 23 or minute > 59:             
        return None
    return hour


def count_by_hour(times):
    counts = [0] * 24                       
    invalid = 0
    for text in times:                       
        hour = parse_hour(text)
        if hour is None:
            invalid += 1
        else:
            counts[hour] += 1
    return counts, invalid


def peak_hour_message(times):
    counts, invalid = count_by_hour(times)

    best_hour = -1
    best_count = 0
    for hour in range(24):                   
        if counts[hour] > best_count:
            best_hour = hour
            best_count = counts[hour]

    if best_count == 0:                      
        return f"Chưa có đơn hàng hợp lệ. Bỏ qua {invalid} dòng lỗi."
    return (f"Giờ cao điểm: {best_hour:02d}:00 - {best_hour:02d}:59 "
            f"({best_count} đơn). Bỏ qua {invalid} dòng lỗi.")


if __name__ == "__main__":
    demo = ["20:15", " 09:05 ", "20:47", "13:30", "24:10", "20:59", "07:60", "9:05"]
    counts, invalid = count_by_hour(demo)
    print(f'parse_hour(" 09:05 "): {parse_hour(" 09:05 ")} | parse_hour("24:10"): {parse_hour("24:10")}')
    print(f"Số đơn lúc 20 giờ: {counts[20]} | số dòng lỗi: {invalid}")
    print(peak_hour_message(demo))
    print(peak_hour_message(["13:10", "08:00", "13:55", "08:30"]))
    print(peak_hour_message(["00:10", "00:50", "23:59"]))
    print(peak_hour_message(["24:00", "ab:cd"]))
    print(peak_hour_message([]))
