import pytest

from drivers.booking_driver import BookingDriver


@pytest.mark.parametrize(
    "seats, age, tickets, expected_seats",
    [
        pytest.param(20, 25, 2, 18, id="standard-booking"),
        pytest.param(1, 13, 1, 0, id="minimum-age-books-last-seat"),
    ],
)
def test_successful_booking(seats, age, tickets, expected_seats):
    # Given a movie with available seats and an eligible customer
    driver = BookingDriver()
    driver.create_movie("Test Movie", seats)
    driver.create_customer("Test Customer", age)

    # When the customer requests tickets
    driver.book_tickets(tickets)

    # Then the booking succeeds and the available seat count decreases
    assert driver.booking_succeeded() is True
    assert driver.seats_remaining() == expected_seats


@pytest.mark.parametrize(
    "seats, age, tickets, expected_message",
    [
        pytest.param(
            20, 12, 2, "Customer does not meet age requirement", id="underage"
        ),
        pytest.param(20, 25, 0, "Invalid ticket quantity", id="zero-tickets"),
        pytest.param(2, 25, 3, "Not enough seats available", id="insufficient-seats"),
        pytest.param(0, 25, 1, "Movie sold out", id="sold-out"),
    ],
)
def test_rejected_booking(seats, age, tickets, expected_message):
    # Given a movie with the specified seat count and a customer
    driver = BookingDriver()
    driver.create_movie("Test Movie", seats)
    driver.create_customer("Test Customer", age)

    # When the customer requests tickets
    driver.book_tickets(tickets)

    # Then the booking is rejected and the available seat count stays the same
    assert driver.booking_succeeded() is False
    assert driver.booking_message() == expected_message
    assert driver.seats_remaining() == seats