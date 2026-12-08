# Containers and infrastructure as code

- A container image contains the application and its runtime
  dependencies, nothing more. It does not contain secrets, test
  data, or credentials. It runs as a non-root user where the
  platform allows it.
- Images are tagged with the release version, not only with a
  moving tag. A tag that moves cannot be rolled back to.
- Infrastructure is defined in code — a declarative file, a
  template, or a script under version control — so the environment
  can be rebuilt from the repo. Manual changes made directly in
  the console drift away from the code and are lost on the next
  rebuild.
- Infrastructure changes are reviewed like code changes, and
  applied through the pipeline, not by hand on a live system.

