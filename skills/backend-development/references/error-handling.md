# Error handling

The full error handling rules behind Step 5 of the backend-development skill.

- A handler never crashes on bad input. Bad input gets a 400 with a
  field error; a missing record gets a 404; a forbidden action gets
  a 403; a server failure gets a 500 with a generic message.
- Error responses have one shape across the whole API, so callers can
  rely on it. Do not invent a new error shape per endpoint.
- Log the full error on the server, with a request ID, and return
  only the safe part to the caller. Stack traces, SQL, file paths,
  and internal names never leave the server.
- Distinguish errors the caller can fix (bad input, missing record)
  from errors only the operator can fix (database down, dependency
  down). The response and the log should make clear which one it is.
- A failed write leaves nothing half-written. Use a transaction
  where two or more writes must succeed together, and roll back on
  failure.
