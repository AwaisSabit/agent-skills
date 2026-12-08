# Smell catalogue

| Smell | What it looks like | Usual fix |
|---|---|---|
| Long function | One function does several jobs and runs past a screenful | Extract functions, one job each |
| Duplicated code | The same logic in two or more places, drifting apart | Extract the shared logic once |
| Magic numbers and strings | Numbers or strings whose meaning is not in the code | Named constants |
| Long parameter list | A function takes many arguments that travel together | Group them into one object |
| Deep nesting | Conditionals inside conditionals, hard to follow | Guard clauses, early returns |
| Feature envy | A function uses another object's data more than its own | Move the logic to the object that owns the data |
| Shotgun surgery | One small change needs edits in many files | Group the related logic together |
| Dead code | Code that never runs, or is commented out | Delete it |
| Primitive obsession | Raw strings and numbers where a small type would say more | A small dedicated type or value object |
| Leaky boundary | Database, network, or file code inside a handler or a template | Move it behind the layer that owns it |
| God object | One class or module knows and does everything | Split by responsibility |

Technical debt is the same catalogue, accumulated: each item is a
shortcut that was taken once and is now paid for on every change.
Record each debt item as a fact — where it is, what it costs — not
as a complaint. Fix the debt that blocks current work first; a
full clean-up of everything at once is a rewrite, not a refactor.
