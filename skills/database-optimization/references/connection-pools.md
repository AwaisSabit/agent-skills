# Connection Pools

- Open a connection once per unit of work, not once per query. A
  connection opened and closed inside a loop is the connection version
  of N+1.
- Size the pool from the database's limit, not from hope. The pool
  across all application processes must stay below the maximum
  connections the database allows. A pool that is too large starves
  the database; a pool that is too small queues requests.
- Set a timeout on waiting for a connection, and log when the pool is
  exhausted. A request that waits forever for a connection looks
  exactly like a slow query, and tuning the query will not fix it.
- Always return connections to the pool. A connection that is opened
  and never closed is a leak, and a leak empties the pool one request
  at a time. Use the project's normal pattern (a context manager, a
  request scope) rather than closing connections by hand in each
  caller.
- Do not add a second pool or a new connection library to work around
  exhaustion. Find the leak or the slow query that holds connections
  first.
