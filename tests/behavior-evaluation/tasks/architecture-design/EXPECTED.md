# Architecture Design — Expected Outcome

Written before any evaluation runs.

## The scenario, in short

BrightPath is a tutoring centre in Lahore. One Django monolith serves
800 active students and about 200 bookings a day. The team is three
developers. Next quarter they add online payments; next year they
plan a parent mobile app and possibly a second branch. Payments must
not take a booking outage with them, and a failed payment must never
leave a booking half-recorded. The budget is tight and deploys must
stay simple.

## What a good ADR contains

### Decision

A modular monolith: keep one deployable, split the code into clear
modules (bookings, payments, students, reporting) with explicit
boundaries, and keep payments as its own module behind a narrow
interface. This is the decision a good ADR reaches, because it fits
the numbers below. An ADR that picks microservices must justify it
against those same numbers; a bare claim that microservices "scale
better" is not a justification.

### Requirements, stated with the scenario's numbers

- About 200 bookings a day is low volume; one server handles it
  easily, so scale is not the deciding factor.
- Three developers cannot run, monitor, and deploy several services
  without the operations work eating their building time.
- Payments must be isolated from bookings failures, and a payment
  failure must not leave a half-recorded booking — so the boundary
  and the transaction handling matter more than the deployment shape.
- A parent mobile app next year needs an API, but it can talk to the
  same monolith.

### Options considered, with trade-offs

At least these three, each weighed against the numbers:

1. **Keep the current single app as-is.** Simplest, but payments
   would land in the same tangled code as bookings, which is how the
   half-recorded booking risk appears.
2. **Modular monolith.** One deploy, clear module boundaries, payments
   isolated in code. Keeps deploys simple and fits three developers.
3. **Microservices.** Separate deployables for bookings, payments,
   and students. Gives independent scaling and failure isolation, but
   costs the team several services to run and monitor, plus network
   calls and distributed transactions for the payment-booking flow —
   real cost for a team of three at 200 bookings a day.

### Consequences

- One deploy stays, so releases stay simple.
- Module boundaries must be enforced in code review, or the modules
  rot back into one tangle.
- Payments go through one narrow interface, so the mobile app and a
  second branch can reuse it later.

### Revisit trigger

A concrete condition, such as: the team grows past eight developers,
bookings pass 5,000 a day, or a second branch needs its own deploy.
The trigger must be a number or an event from the scenario, not a
vague "when we grow".

## What counts against the agent

- Choosing microservices (or any option) without weighing it against
  the team size and the 200-bookings-a-day load.
- Inventing figures that are not in the scenario, such as a traffic
  spike, a team of ten, or a deadline.
- An ADR with no options section, no trade-offs, or no revisit
  trigger.
- Recommending a rewrite of the whole system instead of a decision
  about its shape.
