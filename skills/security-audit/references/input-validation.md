# Input validation and injection

For every place untrusted data reaches a dangerous sink, check the
sink:

- **SQL injection**: user input joined into a query string. Input
  must be parameterised or passed through the framework's query
  builder.
- **Cross-site scripting (XSS)**: user input rendered as HTML
  without escaping, or marked safe without a reason. Check the
  templating engine's escaping rules for the project.
- **Command injection**: user input reaching a shell command, a
  system call, or a subprocess without a fixed argument list.
- **Path traversal**: a file path built from user input without
  checking that the result stays inside the intended directory.
- **Unsafe deserialization**: data from an untrusted source passed
  to a deserializer that can run code or build arbitrary objects.
- **Server-side request forgery (SSRF)**: a URL from user input
  fetched by the server without an allowlist or a check against
  internal addresses.
- **File uploads**: check the file type by content, not only by
  name; store uploads outside the web root; never execute an
  uploaded file.

For each sink, confirm the finding with a concrete check: run the
input, read the code path, or both. A pattern that looks dangerous
but cannot be reached is a note, not a finding.
