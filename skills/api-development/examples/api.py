"""A small items API handler: validation, pagination, consistent errors.

No framework and no network: the handler takes a plain dict of query
parameters and an optional auth token, and returns (status, payload).
"""

ITEMS = [{"id": i, "name": f"item-{i}"} for i in range(1, 26)]


def error(status, code, message):
    return status, {"error": {"code": code, "message": message}}


def list_items(params, token=None):
    """List items with pagination. token must be "secret-token"."""
    if token != "secret-token":
        return error(401, "unauthorized", "A valid token is required.")
    try:
        page = int(params.get("page", 1))
        per_page = int(params.get("per_page", 10))
    except (TypeError, ValueError):
        return error(400, "invalid_parameter", "page and per_page must be integers.")
    if page < 1:
        return error(400, "invalid_parameter", "page must be 1 or greater.")
    if per_page < 1 or per_page > 100:
        return error(400, "invalid_parameter", "per_page must be between 1 and 100.")
    total = len(ITEMS)
    total_pages = (total + per_page - 1) // per_page
    if page > total_pages:
        return error(404, "not_found", f"Page {page} does not exist.")
    start = (page - 1) * per_page
    return 200, {
        "data": ITEMS[start:start + per_page],
        "meta": {"page": page, "per_page": per_page, "total": total, "total_pages": total_pages},
    }
