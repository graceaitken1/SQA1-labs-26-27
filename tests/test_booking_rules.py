from app.booking_rules import booking_error, places_remaining


def test_places_remaining():
    # Capacity 10, with bookings of 2 and 3 places: 5 should be left
    assert places_remaining(10, [2, 3]) == 5


def test_valid_booking_has_no_error():
    # Capacity 10, no bookings yet: booking 2 places should be allowed (no error)
    assert booking_error(10, [], 2) is None


def test_full_event_is_rejected():
    # Check that the correct error message is returned when the event is full
    assert booking_error(5, [5], 1) == "Sorry, there are not enough places left."


def test_party_size_of_one_is_allowed():
    assert booking_error(10, [], 1) is None


def test_party_size_of_zero_is_rejected():
    assert booking_error(10, [], 0) == "Please book at least one place."


def test_maximum_party_size_is_allowed():
    assert booking_error(10, [], 4) is None


def test_booking_exactly_fills_remaining_capacity():
    assert booking_error(10, [4, 3], 3) is None