# ADR-001: Keep online ordering as one deployable unit

Status: accepted

## Context

A neighbourhood bakery needs online ordering: customers browse the
menu, place an order, pay, and get a confirmation. Two developers
build and run the system. Stated assumptions: 120 orders a day, a
peak of 40 requests a minute.

## Options considered

1. Modular monolith: one deployable unit, with modules for menu,
   ordering, payments, and notifications behind clear interfaces.
2. Microservices: four services (menu, ordering, payments,
   notifications), each deployed separately, talking over the network.

## Decision

Option 1, the modular monolith.

## Consequences

Good: one deployment, one database, one place to look when something
fails, and the two developers can run it in about 2 hours a week.
Bad: if one part fails, the whole shop is down until it is fixed;
the team must keep module boundaries honest so the monolith does
not turn into one tangled module.

## Review trigger

Revisit this decision if peak load passes 500 requests a minute
sustained, if a third team starts owning part of the system, or if
one part needs to scale or deploy independently of the rest.
