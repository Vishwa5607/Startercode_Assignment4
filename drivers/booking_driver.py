"""Application Driver: the only test code that knows how the system is built."""
from movie_booking.booking_system import BookingSystem
from movie_booking.customer import Customer
from movie_booking.movie import Movie


class BookingDriver:
    def __init__(self):
        self._system = BookingSystem()
        self._movie = None
        self._customer = None
        self._result = None

    # Set up
    def create_movie(self, seats, title="The Batman"):
        self._movie = Movie(title, seats)

    def create_customer(self, age, name="John"):
        self._customer = Customer(name, age)

    # Action
    def book_tickets(self, count):
        self._result = self._system.book_ticket(self._customer, self._movie, count)

    # Observations
    def booking_succeeded(self):
        return self._result["success"]

    def booking_message(self):
        return self._result["message"]

    def seats_remaining(self):
        return self._movie.available_seats
