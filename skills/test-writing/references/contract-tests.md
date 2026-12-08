# Contract tests

The full section 11 from the test-writing skill: contract tests where two sides must agree.

### 11. Write contract tests where two sides must agree

A contract test checks that a producer and a consumer agree on the
shape of a request or a response, without running the whole system:

- **Request and response contracts.** For each endpoint, the contract
  states the fields, their types, which are required, and what values
  are allowed. A test asserts that the real response matches the
  contract exactly — including that no unexpected field appears and no
  required field is missing.
- **Schema validation.** Validate responses against the published
  schema. A field that changes type, a renamed key, or a new required
  field breaks every consumer that depends on the old shape. The
  contract test is what catches that before release.
- **Consumer-provider compatibility.** The consumer's test states what
  it needs; the provider's test states what it supplies. When either
  side changes, the contract test fails on the side that broke the
  agreement, which tells you where the fix belongs.

A small contract check needs no extra dependency. For a response
payload that must carry exactly three fields, plain checks are
enough:

```python
def check_price_contract(payload):
    """Check a price response payload against its contract."""
    assert set(payload) == {"currency", "amount_cents", "formatted"}
    assert payload["currency"] == "PKR"
    assert isinstance(payload["amount_cents"], int)
    assert payload["amount_cents"] >= 0
    assert payload["formatted"] == format_price(payload["amount_cents"])


check_price_contract(
    {"currency": "PKR", "amount_cents": 12345, "formatted": "Rs 123.45"}
)
```

A contract test is not an integration test. It does not check that the
endpoint does the right thing — only that the two sides agree on the
shape. Both kinds are needed: a correct shape with wrong data still
fails the user.

Back to [the test-writing skill](../SKILL.md).
