# Scenario: BrightPath Tutoring Centre

BrightPath is a tutoring centre in Lahore. It runs one Django
application that handles student records, class bookings, and
reporting. The facts below are the whole situation; do not assume
anything beyond them.

## Today

- 800 active students.
- About 200 bookings a day.
- One Django monolith, one database, one server.
- The code has grown without clear boundaries: booking logic, student
  records, and reporting are mixed together in the same modules.
- The team is three developers. All three deploy, and all three fix
  production problems.
- The budget is tight. There is no money for extra servers or for a
  managed platform that charges per service.

## What is planned

- Next quarter: online payments, so parents can pay for bookings
  from their phones.
- Next year: a parent mobile app that shows bookings and payment
  history.
- Possibly a second branch, which would share the same booking rules
  but keep its own students and classes.

## What must hold

- A payment failure must never leave a booking half-recorded.
- A problem in payments must not stop parents from viewing or
  changing bookings.
- Deploys must stay simple enough for three developers to run safely.
- The mobile app will need an API for bookings and payments.

## The question

Choose the shape of the system for the next two years: keep the
monolith as it is, turn it into a modular monolith, or split it into
microservices. Record the decision, the options, and the trade-offs.
