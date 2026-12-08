"""Step definitions. Every step goes through the Application Driver."""
import pytest
from pytest_bdd import given, parsers, scenarios, then, when

from drivers.booking_driver import BookingDriver

scenarios("movie_booking.feature")


@pytest.fixture
def driver():
    return BookingDriver()


@given(parsers.parse("a movie has {seats:d} available seats"))
def movie_with_seats(driver, seats):
    driver.create_movie(seats)


@given(parsers.parse("a customer is {age:d} years old"))
def customer_of_age(driver, age):
    driver.create_customer(age)


@when(parsers.parse("the customer books {count:d} tickets"))
def books_tickets(driver, count):
    driver.book_tickets(count)


@then("the booking is successful")
def booking_successful(driver):
    assert driver.booking_succeeded()


@then(parsers.parse('the booking is rejected with "{message}"'))
def booking_rejected(driver, message):
    assert not driver.booking_succeeded()
    assert driver.booking_message() == message


@then(parsers.parse("{seats:d} seats remain available"))
def seats_remain(driver, seats):
    assert driver.seats_remaining() == seats
