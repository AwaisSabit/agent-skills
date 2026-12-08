from billing import calculate_invoice


def test_regular_customer():
    items = [{"type": "book", "price": 100.0, "qty": 1}]
    assert calculate_invoice(items, "regular") == 100.0


def test_student_discount():
    items = [{"type": "book", "price": 100.0, "qty": 1}]
    assert calculate_invoice(items, "student") == 90.0


def test_teacher_discount():
    items = [{"type": "book", "price": 100.0, "qty": 1}]
    assert calculate_invoice(items, "teacher") == 85.0


def test_unknown_customer_type_no_discount():
    items = [{"type": "book", "price": 100.0, "qty": 1}]
    assert calculate_invoice(items, "guest") == 100.0


def test_mixed_items_student():
    items = [
        {"type": "book", "price": 100.0, "qty": 2},
        {"type": "pen", "price": 50.0, "qty": 2},
    ]
    assert calculate_invoice(items, "student") == 270.0


def test_bulk_discount_above_threshold():
    items = [{"type": "book", "price": 1000.0, "qty": 6}]
    assert calculate_invoice(items, "regular") == 5700.0


def test_no_bulk_discount_at_threshold():
    items = [{"type": "book", "price": 1000.0, "qty": 5}]
    assert calculate_invoice(items, "regular") == 5000.0


def test_empty_items():
    assert calculate_invoice([], "regular") == 0.0
