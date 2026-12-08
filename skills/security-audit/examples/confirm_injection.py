"""Confirm the SQL injection finding by running the attack, not only
reading the code. Uses the sample module's own functions.

Expected output:
    normal lookup: [('Ali', 'ali@example.com')]
    injection lookup: [('Ali', 'ali@example.com')]
    safe lookup with the same input: []
"""

from sample_vulnerable import find_user_by_email, find_user_by_name_safe

INJECTION = "' OR '1'='1"

print("normal lookup:", find_user_by_email("ali@example.com"))
print("injection lookup:", find_user_by_email(INJECTION))
print("safe lookup with the same input:", find_user_by_name_safe(INJECTION))
