Feature: Movie ticket booking
  As a customer
  I want to book movie tickets
  So that a seat is reserved for me

  Scenario: Successful booking
    Given a movie has 20 available seats
    And a customer is 25 years old
    When the customer books 2 tickets
    Then the booking is successful
    And 18 seats remain available

  Scenario: Customer at the minimum age books the last seats
    Given a movie has 3 available seats
    And a customer is 13 years old
    When the customer books 3 tickets
    Then the booking is successful
    And 0 seats remain available

  Scenario: Underage customer is rejected
    Given a movie has 20 available seats
    And a customer is 12 years old
    When the customer books 1 tickets
    Then the booking is rejected with "Customer does not meet age requirement"
    And 20 seats remain available

  Scenario Outline: Ticket quantity must be greater than zero
    Given a movie has 20 available seats
    And a customer is 25 years old
    When the customer books <quantity> tickets
    Then the booking is rejected with "Invalid ticket quantity"
    And 20 seats remain available

    Examples:
      | quantity |
      | 0        |
      | -1       |

  Scenario: Not enough seats available
    Given a movie has 2 available seats
    And a customer is 25 years old
    When the customer books 3 tickets
    Then the booking is rejected with "Not enough seats available"
    And 2 seats remain available

  Scenario: Sold-out movie
    Given a movie has 0 available seats
    And a customer is 25 years old
    When the customer books 1 tickets
    Then the booking is rejected with "Movie sold out"
    And 0 seats remain available
