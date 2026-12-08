"""A small validated request handler: create an order.

Pure standard library, so it runs anywhere. The handler validates the
payload, returns a structured error instead of raising on bad input,
and never trusts the caller-supplied price: it looks the price up
from the catalogue.
"""

CATALOGUE = {"tea": 120, "coffee": 180, "cake": 350}


class ValidationError(Exception):
    def __init__(self, field, message):
        super().__init__(message)
        self.field = field
        self.message = message


def validate_order(payload):
    if not isinstance(payload, dict):
        raise ValidationError("payload", "request body must be an object")
    item = payload.get("item")
    if not isinstance(item, str) or not item.strip():
        raise ValidationError("item", "item is required and must be text")
    if item not in CATALOGUE:
        raise ValidationError("item", f"unknown item: {item!r}")
    quantity = payload.get("quantity")
    if not isinstance(quantity, int) or isinstance(quantity, bool):
        raise ValidationError("quantity", "quantity must be a whole number")
    if quantity < 1 or quantity > 20:
        raise ValidationError("quantity", "quantity must be between 1 and 20")
    return item, quantity


def handle_create_order(payload):
    """Return (status_code, body). Never raises on bad input."""
    try:
        item, quantity = validate_order(payload)
    except ValidationError as err:
        return 400, {"error": {"field": err.field, "message": err.message}}
    total = CATALOGUE[item] * quantity
    return 201, {"item": item, "quantity": quantity, "total_pkr": total}
