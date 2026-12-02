def add_booking(bookings, slot):
    start, end = slot
    if start < end:
        start1, end1 = bookings[0]
        if end1 <= start or end <= start1:
            bookings.append(slot)
            return f"'ACCEPT'; danh sách thành {bookings}"
    return f"'REJECT'; danh sách không đổi"

assert add_booking([(9, 10)], (10, 11)) == f"'ACCEPT'; danh sách thành [(9, 10), (10, 11)]"
assert add_booking([(9, 10)], (9, 11)) == f"'REJECT'; danh sách không đổi"
assert add_booking([(9, 10)], (12, 12)) == f"'REJECT'; danh sách không đổi"