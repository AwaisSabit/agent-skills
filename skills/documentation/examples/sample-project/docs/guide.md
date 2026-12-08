# User guide

`sampleproj` is a tiny example package. It has one function, `greet`,
and one command-line entry point.

## Greet someone

```python
from sampleproj import greet

print(greet("Ali"))
```

This prints: Hello, Ali!

## Run it from the command line

```text
python -m sampleproj
```

This prints: Hello from sampleproj
