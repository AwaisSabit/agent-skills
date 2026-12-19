# Typing and Dataclasses

Type hints are documentation the tools can check. They earn their
keep on the public surface of a module — function signatures and
data shapes — not on every local variable.

## What to type

- Every public function: parameters and return value.
- Data that crosses a module boundary: a dataclass with typed
  fields.
- Collections with their contents: `list[OrderLine]`,
  `dict[str, int]`, `tuple[OrderLine, ...]`.
- Optional values honestly: `str | None` when `None` is a real
  answer, and handle that case where the value is used. A hint that
  hides `None` is worse than no hint.

Local variables usually infer well. Annotate one when the inferred
type is unclear to a reader, not by routine.

## Dataclasses for data

```python
from dataclasses import dataclass
from decimal import Decimal

@dataclass(frozen=True)
class OrderLine:
    name: str
    unit_price: Decimal
    quantity: int = 1

    def __post_init__(self) -> None:
        if self.quantity < 1:
            raise ValueError("quantity must be at least 1")
```

- `frozen=True` for values: a priced line, a coordinate, a config
  snapshot. Immutability removes a class of "who changed this?"
  bugs and makes the object safe to share and hash.
- Validate in `__post_init__` so an invalid object cannot be
  constructed at all. Callers then trust the object instead of
  re-checking it everywhere.
- Computed values are `@property`, not stored fields. A stored total
  can disagree with its lines; a computed one cannot.
- `field(default_factory=list)` for mutable defaults — never a bare
  `= []`, which every instance would share.
- Reach for a plain class when behaviour and identity matter more
  than data: connections, services, stateful workers. Dataclasses
  are for data with light behaviour.

## Enums, Decimal, Path

- A fixed set of choices is an `Enum`, not strings compared by hand.
  A typo in a string comparison fails silently; a typo in an enum
  member fails loudly. Give members values when they are stored or
  sent: `class Discount(Enum): STUDENT = Decimal("0.10")`.
- Money is `Decimal`, constructed from strings (`Decimal("0.10")`,
  not `Decimal(0.1)`), with the rounding mode stated where rounding
  happens.
- Paths are `pathlib.Path`. Joining, suffix checks, and existence
  tests read clearly, and the same code works across operating
  systems.

## Honest limits of typing

Hints catch mismatched shapes, not wrong logic. A function can be
fully typed and still compute the wrong total. Run the type checker
the project uses, fix what it reports in code you touched, and keep
the tests — they check different things.
