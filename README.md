# Movie Ticket Booking System

CSCN73010 Assignment 4: Python packaging and automated acceptance testing.

## Build

    python3 -m venv .venv
    source .venv/bin/activate          # Windows: .venv\Scripts\activate
    python -m pip install --upgrade pip build
    python -m build
    ls dist
    deactivate

## Install in a clean environment

    python3 -m venv .venv-clean
    source .venv-clean/bin/activate    # Windows: .venv-clean\Scripts\activate
    pip install dist/movie_booking_system-1.0.0-py3-none-any.whl
    movie-booking
    movie-booking --age 10
    pip show movie-booking-system
    deactivate

## Test

    source .venv/bin/activate          # Windows: .venv\Scripts\activate
    pip install -e ".[test]"
    pytest -v
