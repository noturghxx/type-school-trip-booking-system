from rules import can_book, booking_status

LIMIT_CASES = [
    (44, 3, "booked"),         # TC1 - مقعد متاح، وباقي 3 أيام
    (45, 3, "waiting_list"),   # TC2 - اكتملت 45 مقعد، ينتقل لقائمة الانتظار
]

SPECIAL_CASES = [
    (False, 47, "held"),       # TC3 - بدون موافقة، قبل مرور 48 ساعة
    (False, 48, "cancelled"),  # TC4 - بدون موافقة، مرّت 48 ساعة
]


def test_limits():
    for booked_seats, days_before_trip, expected in LIMIT_CASES:
        result = can_book(booked_seats, days_before_trip)
        assert result == expected, f"Expected {expected}, got {result}"


def test_special():
    for has_consent, hours_since_booking, expected in SPECIAL_CASES:
        result = booking_status(has_consent, hours_since_booking)
        assert result == expected, f"Expected {expected}, got {result}"


if __name__ == "__main__":
    test_limits()
    test_special()
    print("All tests passed!")
