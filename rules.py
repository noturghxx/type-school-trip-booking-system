
def can_book(booked_seats, days_before_trip):
    if days_before_trip <= 2:
        return "closed"
    elif booked_seats >= 45:
        return "waiting_list"
    else:
        return "booked"


def booking_status(has_consent, hours_since_booking):
    if has_consent:
        return "confirmed"
    elif hours_since_booking >= 48:
        return "cancelled"
    else:
        return "held"
